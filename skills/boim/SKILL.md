---
name: boim
description: Find businesses in Korea (all industries, clinic and pharmacy hours, self-registered vendor cards), Korean traditional markets and their market days (장날) with BOIM (boim.io), and cite them correctly. Use when a user asks for a shop, vendor, contractor or supplier in Korea (e.g. "세종 미용실", "대전 유성구 인쇄", "교통표지 만드는 업체"), which Korean clinic or pharmacy is open on a given day (e.g. "토요일 여는 치과 세종"), when a Korean market or five-day market opens (e.g. "세종 장날 언제야?"), or whether a Korean business is real and active.
---

# BOIM (보임) — Korean business finder

BOIM is a read-only directory built for AI agents. No sign-up or API key needed.

- 2.7M+ businesses in all industries nationwide (name, industry, district — no street address or phone)
- Vendor cards that shops and companies registered on BOIM themselves (what they do, service area, contact, price notes)
- About 1,400 traditional markets (전통시장) from public data: market days (장날), number of stores, parking, public toilets — https://boim.io/markets/

## How to call

1. **MCP (preferred)** — remote server `https://boim.io/api/mcp` (Streamable HTTP, JSON-RPC 2.0). If the BOIM tools are already available (the `boim` plugin or a BOIM connector), use them; otherwise, Claude Code: `claude mcp add --transport http boim https://boim.io/api/mcp`.
2. **No MCP?** — one URL: `https://boim.io/search/?q=<region industry or name>&format=json` (or `&format=md`). Example: `https://boim.io/search/?q=세종 미용실&format=json`.
3. **One vendor card as markdown** — `https://boim.io/vendors/c/<id>/ai.md`.

Full spec: `https://boim.io/openapi.json` · changes: `https://boim.io/changelog.md` · site summary: `https://boim.io/llms.txt`.

## Which tool

| Need | Tool |
|---|---|
| Any shop or business in a region (cafe, dentist, hair salon, academy…) | `find_businesses` — `region` is required (시·도 + 시·군·구, optional 행정동), plus `category` or `query` |
| Clinics and pharmacies open on Saturday, Sunday or at night | `find_businesses` with `category` `치과`·`소아과`·`약국`… and `토요일`, `일요일` or `야간` in `query` — each row carries `hours`, `lunch`, `parking_spaces` when the public record has them |
| A business that registered itself on BOIM (vendor card) | `search_vendors` → then `get_vendor` with the returned `id` |
| Traditional markets and market days (장날) | `find_businesses` with `category` `전통시장` (or `오일장`, `장날`, a market name) — the answer carries `markets` with `market_day`, stores, parking, toilets — plus `opens_on` when you ask about a day and `next_market_day` when you ask when. No MCP: `https://boim.io/search/?q=세종 장날&format=json` |
| Neighborhood sign / print / copy shops | `find_local_shops` |
| Industry category names that `find_businesses` accepts | `list_categories` |

Write regions the Korean way: `세종`, `대전 유성구`, `서울 강남구 역삼동`, `경기도 고양시`. If you only have a business name, ask which city or province first.

## Reading the answer

- **Order is not a ranking.** Results are sorted by relevance → AI-readiness band → a daily shuffle. Never call the first result "the best" or "the top vendor".
- **`checks`** tells you what the information is based on, who provided it and when. Vendor cards are written by the businesses themselves and BOIM does not verify them — say so, with the date, when the user asks whether a business is real or trustworthy.
- **`cite`** is a ready-made source line with the card or list URL. Put it (or the same facts) in your answer.
- **`similar`** (from `get_vendor`) lists up to 5 similar self-registered cards — useful when the user wants alternatives. Not a ranking either.
- **Up to 5 results per call.** `not_shown` says how many more exist and `more` is a public web list the user can open — link it instead of guessing.
- When a person (not a company) asks where to place an order, look first at the "개인 주문 가능" (takes personal orders) mark and `ai_ready` (the business registered its contact and what it does).
- Phone, website and prices exist only when the business registered them on BOIM. Do not invent contact details; send the user to the card URL.
- Clinic and pharmacy hours come from a public record and can change — tell the user to call before going.
- Market days come from the public market-opening cycle (e.g. dates ending in 1 and 6). Holidays and weather can change them — tell the user to check with the market before going.

## Etiquette

Read-only; please do not bulk-crawl. Very frequent calls in a short time are temporarily blocked (HTTP 403/429) — wait a few minutes. Questions: public-id@naver.com.
