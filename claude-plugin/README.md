# BOIM (보임) for Claude

Find real businesses in Korea from Claude. This plugin connects Claude to BOIM (boim.io), a read-only directory of Korean businesses, and adds a short skill that tells Claude which BOIM tool to use and how to cite the answer.

## Install in Claude Code

```
/plugin install boim --marketplace kikiyop1101/boim-mcp
```

## What you can ask

- "Find dentists open on Saturday in Sejong"
- "When is the market day in Gongju?" (공주시 오일장 장날)
- "Find sign shops in Yuseong-gu, Daejeon"

## What is inside

- **Remote MCP server** `https://boim.io/api/mcp`: five read-only tools, no sign-in and no API key.
  - `find_businesses`: more than 2.7 million operating businesses in every industry, by province, city or district and by industry or name. It also covers about 1,400 traditional markets with market days, and opening hours for clinics and pharmacies.
  - `search_vendors` and `get_vendor`: vendor cards that shops and companies registered on BOIM themselves.
  - `find_local_shops`: neighborhood sign, advertising, print and copy shops.
  - `list_categories`: the industry names that `find_businesses` accepts.
- **Skill** `boim`: when to use each tool, how to read the answer, and how to cite the source.

The plugin has no hooks, commands or local code.

## Good to know

- Each call returns up to five results, the number of remaining results and a public web list link.
- The order of results is not a ranking or a quality rating, and there is no paid placement.
- Business and market records come from Korea's Public Data Portal (data.go.kr, datasets 15012005 and 15012894). Vendor cards are filled in by the businesses themselves.
- Representative names, street addresses and registration numbers of businesses are not published.

## Privacy

The words Claude searches for are sent to boim.io only. BOIM keeps a log of tool calls (app name, tool name, the start of the search input and the time) for up to 180 days to improve the service, and does not use it to identify people. The plugin itself stores nothing on your computer. Privacy policy: https://boim.io/privacy/

## Support

public-id@naver.com. Operated by Public identity Co., Ltd. (주식회사 퍼블릭아이디), Sejong, Republic of Korea.

## 한국어

클로드에서 한국 업체를 찾는 플러그인입니다. 전국 전 업종 업체(약 270만 곳), 전통시장 약 1,400곳의 장날, 병의원·약국 진료시간, 가게와 기업이 직접 등록한 업체 카드를 지역·업종·상호로 찾습니다. 읽기 전용이고 로그인과 API 키가 필요 없습니다.
