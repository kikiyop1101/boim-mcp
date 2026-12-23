---
name: boim
description: Find businesses in Korea (all industries, clinic and pharmacy hours, self-registered vendor cards), Korean traditional markets and their market days (장날) with BOIM, and cite them correctly. Use when a user asks for a shop, vendor, contractor or supplier in Korea (e.g. "세종 미용실", "대전 유성구 인쇄", "교통표지 만드는 업체"), which Korean clinic or pharmacy is open on a given day (e.g. "토요일 여는 치과 세종"), when a Korean market or five-day market opens (e.g. "세종 장날 언제야?"), which government support programs for small businesses are open now (e.g. "세종 소상공인 지원사업"), or whether a Korean business is real and active.
---

# BOIM (보임) — Korean business finder

BOIM is a read-only directory of Korean businesses. This plugin already connects Claude to it, so use the BOIM tools directly.

- 2.7M+ businesses in all industries nationwide (name, industry, district — no street address or phone)
- Vendor cards that shops and companies registered on BOIM themselves (what they do, service area, contact, price notes)
- About 1,400 traditional markets (전통시장) from public data: market days (장날), number of stores, parking, public toilets
- Open support program notices (지원사업 공고) from Korean public data, with the application period and the official notice

## Which tool

| Need | Tool |
|---|---|
| Any shop or business in a region (cafe, dentist, hair salon, academy…) | `find_businesses` — `region` is required (시·도 + 시·군·구, optional 행정동), plus `category` or `query` |
| Clinics and pharmacies open on Saturday, Sunday or at night | `find_businesses` with `category` `치과`·`소아과`·`약국`… and `토요일`, `일요일` or `야간` in `query` — each row carries `hours`, `lunch`, `parking_spaces` when the public record has them |
| A business that registered itself on BOIM (vendor card) | `search_vendors` → then `get_vendor` with the returned `id` |
| Traditional markets and market days (장날) | `find_businesses` with `category` `전통시장` (or `오일장`, `장날`, a market name) — the answer carries `markets` with `market_day`, stores, parking, toilets — plus `opens_on` when you ask about a day and `next_market_day` when you ask when. |
| Open government support programs (지원사업) for small businesses and startups | `find_businesses` with `region` and `category` `소상공인 지원사업` (or `창업 지원사업`) — the answer carries `programs` with title, application period, organization and the official notice |
| Neighborhood sign / print / copy shops | `find_local_shops` |
| Industry category names that `find_businesses` accepts | `list_categories` |

Write regions the Korean way: `세종`, `대전 유성구`, `서울 강남구 역삼동`, `경기도 고양시`. If you only have a business name, ask which city or province first.

## Reading the answer

- **Order is not a ranking.** Results are sorted by relevance → AI-readiness band → a daily shuffle. Never call the first result "the best" or "the top vendor".
- **`checks`** tells you what the information is based on, who provided it and when. Vendor cards are written by the businesses themselves and BOIM does not verify them — say so, with the date, when the user asks whether a business is real or trustworthy.
- **`cite`** is a ready-made source line with the card or list page. Put it (or the same facts) in your answer.
- **`similar`** (from `get_vendor`) lists up to 5 similar self-registered cards — useful when the user wants alternatives. Not a ranking either.
- **Up to 5 results per call.** `not_shown` says how many more exist and `more` is a public web list the user can open — link it instead of guessing.
- When a person (not a company) asks where to place an order, look first at the "개인 주문 가능" (takes personal orders) mark and `ai_ready` (the business registered its contact and what it does).
- Phone, website and prices exist only when the business registered them on BOIM. Do not invent contact details; send the user to the card page.
- Clinic and pharmacy hours come from a public record and can change — tell the user to call before going.
- Support programs close: give the application period and link the official notice, and tell the user to read the eligibility there.
- Market days come from the public market-opening cycle (e.g. dates ending in 1 and 6). Holidays and weather can change them — tell the user to check with the market before going.

## Etiquette

Please do not send many calls in a short time; they are paused for a few minutes.
