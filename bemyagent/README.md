# BOIM relay for Be My Agent

Be My Agent (Kakao Enterprise's AI agent marketplace) lists only MCP servers that it runs itself from a Git build.
This folder is that build: a small relay that accepts MCP Streamable HTTP at `/mcp` and forwards each request,
unchanged, to the BOIM endpoint `https://boim.io/api/mcp`. Tools, inputs and answers are exactly BOIM's.

| | |
|---|---|
| Builder settings | Git URL `https://github.com/kikiyop1101/boim-mcp` · branch `main` · Dockerfile path `bemyagent/Dockerfile` · container port `8000` |
| Endpoint in the container | `POST /mcp` (also `/`) · health check `GET /health` |
| Upstream | fixed to `https://boim.io/api/mcp` (env `BOIM_UPSTREAM` only for testing) — no caller-supplied URLs |
| Headers passed | `Content-Type`, `Accept`, `Mcp-Session-Id`, `Mcp-Protocol-Version`, `Last-Event-ID` (no `Authorization`) |
| Dependencies | Python standard library only |

Run locally: `PORT=8000 python bemyagent/server.py`, then point any MCP client at `http://localhost:8000/mcp`.

Free tier limits are BOIM's: up to 5 results per call with `not_shown` and `more`; very heavy use is briefly blocked (HTTP 403/429).
Contact: public-id@naver.com
