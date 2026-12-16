# BitePool
**Small budgets. Bigger together.**

Independent campus demand-pooling concept for the Swiggy Thought for Food challenge. Students submit separate meal requests; BitePool matches compatible requests into a shared restaurant delivery at a campus pickup point.

## Run on Windows
1. Extract the ZIP. Open Command Prompt in the BitePool folder (type `cmd` in File Explorer's address bar).
2. Run `python --version` (Python 3.10+ required; `py` also works on Windows).
3. Run `python app.py`.
4. Open http://127.0.0.1:8000 in Chrome. Click **Load 12 demo requests**. Edit assumptions or enter your own requests.
5. Stop with Ctrl+C. No installation, API key, database or internet needed. If port 8000 is occupied, run `set PORT=8001` then `python app.py` and open port 8001.

## Tests
`python -m unittest discover -s tests -v`

## Architecture
Browser HTML/CSS/JS -> JSON HTTP API -> Python matching engine -> result dashboard. `GET /api/config`, `GET /health`, `POST /api/optimize`. Input requests contain name (alias), budget, diet, hub, window. Optional settings: individual_fee, trip_cost, discount_pct, capacity, min_pool. Menu is in engine.py. All data stays in browser memory during the session, except explicitly exported JSON. The server keeps no persistent orders.

## Matching method
Group by pickup hub and delivery window; evaluate each restaurant and possible pool size from the configured minimum to capacity. Select cheapest compatible meal per person, add rounded-up equal delivery share, reject unaffordable choices. Greedily choose largest feasible pool, breaking ties by modeled savings. Repeat without double matching. This is a heuristic, not a proof of globally optimal assignment. No LLM or machine learning is used or claimed. Diet labels are broad and do not guarantee allergen safety.

## Default demo (synthetic)
12 requests, 10 matched, 2 pools, 2 unmatched. Matched students' modeled checkout total falls from Rs 1270 to Rs 1021 (Rs 249, 19.6%). Assumed trips fall from 10 to 2; actual logistics may differ. Individual delivery charge proxy Rs 300 versus pooled trip cost proxy Rs 90; these are not verified carrier costs or profit. Rs 45 hypothetical restaurant discount and Rs 6 rounding surplus are tracked. No taxes, packaging or platform fees. Results exclude unmatched orders. A real comparison must use actual charges, current batching, capacity and partner compensation.

## Team workflow
Member A: own `engine.py`, tests, menu validation, economics and scenario comparisons. Member B: own `static/`, campus research coordination, business case and demo recording. Both: recruit respondents, verify rules and rehearse. Each should understand and review the other's code. Use a shared private GitHub repo initially; one creates the repo, adds the other as collaborator, pushes extracted source. Work on separate branches and review pull requests before merging. Do not commit survey respondent personal details. Disclose AI assistance according to challenge rules.

## Before submitting
Read `submission/TEAM_CHECKLIST.md` and `submission/BUSINESS_CASE.md`. The latter is editable slide copy, not a completed submission deck. Replace research placeholders with your genuine findings. Confirm challenge eligibility, deadline, permitted AI use, prototype format, slide limit, video duration and required links in the official portal. No portal submission has been made.

## Scope boundaries
No live Swiggy API/MCP, restaurant contracts, payment, real order creation, forecasting, authentication, persistent storage, routing, food safety verification or production hosting. The local standard-library HTTP server is for demonstration only; do not expose it publicly. Use synthetic aliases; do not collect real names or sensitive details. Refresh resets the queue. No verified commercial impact or original market novelty is claimed.
