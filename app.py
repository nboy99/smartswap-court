import os
from typing import Optional
import httpx
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware

LIFI_BASE = "https://li.quest/v1"
API_KEY = os.getenv("LIFI_API_KEY")

app = FastAPI(title="SmartSwap Court API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict to your deployed frontend origin before production.
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


async def lifi_get(path: str, params: dict):
    headers = {}
    if API_KEY:
        headers["x-lifi-api-key"] = API_KEY
    try:
        async with httpx.AsyncClient(timeout=25) as client:
            response = await client.get(f"{LIFI_BASE}/{path}", params=params, headers=headers)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=exc.response.status_code, detail=exc.response.text[:1000])
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=f"LI.FI request failed: {exc}")


@app.get("/api/quote")
async def quote(
    fromChain: int = Query(..., gt=0),
    toChain: int = Query(..., gt=0),
    fromToken: str = Query(..., min_length=3),
    toToken: str = Query(..., min_length=3),
    fromAmount: str = Query(..., min_length=1),
    fromAddress: Optional[str] = None,
):
    params = {
        "fromChain": fromChain,
        "toChain": toChain,
        "fromToken": fromToken,
        "toToken": toToken,
        "fromAmount": fromAmount,
    }
    if fromAddress:
        params["fromAddress"] = fromAddress
    data = await lifi_get("quote", params)
    return {"provider": "LI.FI", "source": f"{LIFI_BASE}/quote", "quote": data}


@app.get("/api/status")
async def status(
    txHash: str = Query(..., min_length=10),
    fromChain: int = Query(..., gt=0),
):
    data = await lifi_get("status", {"txHash": txHash, "fromChain": fromChain})
    return {"provider": "LI.FI", "source": f"{LIFI_BASE}/status", "evidence": data}


@app.get("/health")
async def health():
    return {"ok": True, "service": "smartswap-court-api"}
