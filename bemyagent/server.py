"""BOIM MCP relay for Be My Agent (Kakao Enterprise) — Streamable HTTP in, https://boim.io/api/mcp out.

Be My Agent lists only MCP servers it runs itself (Git build), so this container relays each MCP request
to the BOIM endpoint unchanged. The upstream is fixed (no caller-supplied URL); only MCP headers pass through.
Standard library only. PORT (default 8000) · BOIM_UPSTREAM (default https://boim.io/api/mcp).
"""
import os
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UPSTREAM = os.environ.get("BOIM_UPSTREAM", "https://boim.io/api/mcp")
PORT = int(os.environ.get("PORT", "8000"))
PASS_IN = ("Content-Type", "Accept", "Mcp-Session-Id", "Mcp-Protocol-Version", "Last-Event-ID")
PASS_OUT = ("Content-Type", "Mcp-Session-Id", "Cache-Control")
UA = "boim-bemyagent-relay/1.0 (+https://boim.io)"
MAX_BODY = 1_000_000


class Relay(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "boim-relay/1.0"

    def log_message(self, fmt, *args):     # one line per request, no bodies
        print("%s %s" % (self.address_string(), fmt % args), flush=True)

    def _plain(self, code, text):
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _relay(self, method):
        if self.path.split("?")[0].rstrip("/") not in ("", "/mcp"):
            return self._plain(404, "not found — MCP endpoint is /mcp")
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            return self._plain(413, "request too large")
        data = self.rfile.read(n) if n else None
        headers = {k: self.headers[k] for k in PASS_IN if self.headers.get(k)}
        headers["User-Agent"] = UA
        req = urllib.request.Request(UPSTREAM, data=data, headers=headers, method=method)
        try:
            resp = urllib.request.urlopen(req, timeout=60)
        except urllib.error.HTTPError as e:
            resp = e
        except Exception as e:      # upstream unreachable — tell the client in MCP-friendly plain text
            return self._plain(502, f"BOIM upstream unavailable: {type(e).__name__}")
        try:
            self.send_response(resp.status)
            for k in PASS_OUT:
                if resp.headers.get(k):
                    self.send_header(k, resp.headers[k])
            self.send_header("Transfer-Encoding", "chunked")
            self.end_headers()
            while True:              # stream through (JSON or text/event-stream)
                chunk = resp.read1(8192) if hasattr(resp, "read1") else resp.read(8192)
                if not chunk:
                    break
                self.wfile.write(b"%x\r\n%s\r\n" % (len(chunk), chunk))
                self.wfile.flush()
            self.wfile.write(b"0\r\n\r\n")
        finally:
            resp.close()

    def do_GET(self):
        if self.path.split("?")[0] == "/health":
            return self._plain(200, "ok")
        self._relay("GET")

    def do_POST(self):
        self._relay("POST")

    def do_DELETE(self):
        self._relay("DELETE")


if __name__ == "__main__":
    print(f"BOIM relay on :{PORT} -> {UPSTREAM}", flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Relay).serve_forever()
