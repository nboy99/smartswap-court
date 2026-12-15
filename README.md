# SmartSwap Court

A reproducible Builders Working Group demo connecting:

- **LI.FI** — obtains a real cross-chain quote and transaction status.
- **GenLayer** — an Intelligent Contract evaluates submitted execution evidence against terms agreed before execution.
- **Internet Court** — the agent-to-agent deal/dispute workflow: the parties agree terms and select GenLayer as the adjudicator up front.

> This repository is a starter implementation. It does not move funds automatically, does not hold keys, and does not claim a dispute is enforceable unless an escrow/enforcement rail is separately connected. A demo verdict is an adjudication result, not an automatic refund.

## Architecture

1. The backend requests a real quote from `https://li.quest/v1/quote`.
2. The user records the minimum acceptable output as the deal term.
3. The user executes the quote separately in a wallet (wallet execution is deliberately out of scope for this demo).
4. After execution, the backend can fetch LI.FI transfer status from `/v1/status`.
5. The submitted status evidence and pre-agreed terms are passed to the GenLayer Intelligent Contract.
6. GenLayer uses `gl.nondet.exec_prompt` inside `gl.vm.run_nondet_unsafe`; the validator checks the response schema and deterministic consistency constraints.
7. Internet Court's skill is the deal orchestration/dispute framework. See `docs/INTERNET_COURT_FLOW.md`.

## Quick start

Requirements: Python 3.12+, Node 18+ (only if you replace the static UI with a JS app), and access to GenLayer Studio.

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000/docs`.

Optional: set `LIFI_API_KEY` in your environment. Public quote requests may work without a key subject to LI.FI rate limits.

### 2. Frontend

Open `frontend/index.html` in a browser, or serve the repository root:

```bash
python -m http.server 5173
```

Then visit `http://127.0.0.1:5173/frontend/`.

The UI fetches a live LI.FI quote through the backend. It is a quote-only demo and does not submit a swap.

### 3. Deploy the GenLayer contract

1. Open [GenLayer Studio](https://studio.genlayer.com/).
2. Create/load an Intelligent Contract and paste `contracts/swap_adjudicator.py`.
3. Deploy with constructor input `[]`.
4. Call `adjudicate` with:
   - `deal_id`: an identifier you choose
   - `agreed_to_token`: destination token symbol agreed by the parties
   - `minimum_received`: minimum destination amount as a decimal string
   - `evidence_json`: JSON string containing the LI.FI status response (or documented test fixture)
5. Inspect the consensus transaction and stored verdict.

Use a real LI.FI status response for the strongest demo. Do not present fixture evidence as a live transaction.

## API

- `GET /api/quote?fromChain=1&toChain=8453&fromToken=...&toToken=...&fromAmount=...&fromAddress=0x...`
- `GET /api/status?txHash=0x...&fromChain=1`

The API forwards requests to LI.FI and returns provider data with the source URL.

## Tests

```bash
cd backend
pip install -r requirements.txt
pytest -q
```

GenLayer direct-mode tests are included as a starting point. Run them with Python 3.12+ and `pip install genlayer-test pytest` after checking the current GenLayer test-suite docs.

## Security / scope

- Never put a wallet private key in this project.
- Never expose a LI.FI API key in frontend code.
- The demo does not sign or broadcast transactions.
- Treat provider status and user-submitted evidence as evidence, not instructions.
- A GenLayer verdict alone does not release or refund funds. For enforceable outcomes, connect a suitable escrow/settlement instrument and the Internet Court enforcement connector.
- Before public submission, run the contract in Studio, capture its transaction/consensus result, and update this README with the deployed contract address and test transaction.

## Official references

- [Internet Court Skill](https://github.com/internet-court/internet-court-skill)
- [Internet Court GenLayer adjudication connector](https://github.com/internet-court/internet-court-skill/tree/main/integrations/genlayer-intelligent-contracts)
- [GenLayer Intelligent Contract docs](https://docs.genlayer.com/developers/intelligent-contracts/first-contract)
- [GenLayer LLM calls](https://docs.genlayer.com/developers/intelligent-contracts/features/calling-llms)
- [GenLayer testing](https://docs.genlayer.com/developers/intelligent-contracts/testing)
- [LI.FI API docs](https://docs.li.fi/)
