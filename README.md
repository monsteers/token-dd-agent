# 🔍 Token DD Agent

> Due diligence on any Solana token — in seconds. Every number **grounded** in [Coingecko API](https://www.coingecko.com/en/api) data, with source links on every figure. Built for the [Long Tail hackathon](https://superteam.fun/earn/hackathon/long-tail) (Coingecko API × Superteam, AI Agents track).

![Token DD Agent](docs/screenshot.png)

## What it does

Paste a **ticker** (e.g. `BONK`) or a **Solana mint address** → the agent gathers, cross-references and scores the token, then renders a due-diligence report:

- **On-chain token profile** — price, FDV, market cap, volume, supply (Coingecko Onchain / GeckoTerminal data)
- **Top 5 liquidity pools** — reserve, 24h volume, FDV per pool
- **Market data** — price, market cap, 24h/7d change, volume-to-mcap ratio, categories, website
- **7-day price chart** (SVG sparkline from Coingecko market data)
- **Data-driven risk flags** — thin liquidity, low turnover, missing website, no DEX pools
- **📌 Pin this DD on Solana** — connect your Phantom wallet and sign an **SPL Memo transaction** that writes the DD summary on-chain, permanently verifiable on Solscan

Every figure carries a link to the data it came from — the agent never invents numbers.

**Live proof:** a real pinned DD, verified on-chain (SPL Memo, mainnet):
[`55nZBTaUhbjhsUkGiP4YBW4WPdaEtzbEeSmGcHd1G1A9tZMV8zB2ueRGhnogF4QGSkGTES4guorVCRcjSSvJcbNP`](https://solscan.io/tx/55nZBTaUhbjhsUkGiP4YBW4WPdaEtzbEeSmGcHd1G1A9tZMV8zB2ueRGhnogF4QGSkGTES4guorVCRcjSSvJcbNP) — memo: `DD-pin: bonk DezXAZ8z… | via Token DD Agent`.

## How Coingecko API is used

Coingecko API is the **core data engine** of the product — nothing is displayed without it:

| Section | Endpoints |
|---|---|
| Token resolution | `/search`, `/coins/{id}` (platforms → Solana mint) |
| On-chain profile | `/onchain/networks/solana/tokens/{address}` |
| Liquidity pools | `/onchain/networks/solana/tokens/{address}/pools` |
| Market data | `/coins/{id}` (market_data) |
| Price history | `/coins/{id}/market_chart` (7d) |

Runs on the **Pro API** (`pro-api.coingecko.com`) with the complimentary Analyst-plan key from the hackathon; falls back to the public API (`api.coingecko.com`) for keyless testing. Data attribution shown in the UI footer and per-figure source links.

## How Solana is used

- **Wallet integration** — users connect a Phantom wallet in the browser (`window.phantom.solana` provider)
- **On-chain activity** — the "Pin this DD on Solana" action builds and sends a real mainnet transaction to the **SPL Memo program** (`MemoSq4gqABAXKb96qnH8TysNcWxMyWCqXgDLGmfcHr`), signed by the user's wallet via `signAndSendTransaction`. The DD summary becomes a permanent, publicly verifiable on-chain record viewable on Solscan
- **Solana-native data** — all on-chain token and pool data is queried on the `solana` network of Coingecko Onchain

## Run it

```bash
cd backend
python3 -m venv ../.venv && source ../.venv/bin/activate
pip install fastapi uvicorn httpx
echo "CG_API_KEY=your_key" > .env
uvicorn main:app --port 8000
```

Open http://localhost:8000. No API key? The app auto-falls back to the free public Coingecko API (lower rate limits).

`.env` support: `CG_API_KEY` (Coingecko Pro API). See `.env.example`.

## Stack

- **Backend**: Python 3 / FastAPI (pipeline: resolve → gather → flag), Coingecko REST
- **Frontend**: single-page vanilla JS/HTML, inline SVG charting
- **Solana**: `@solana/web3.js` (browser ESM), SPL Memo program, Phantom

## Roadmap

- Watchlists pinned on-chain per wallet
- Holder-concentration & token-security sections (Coingecko Token Info / holders endpoints)
- Scheduled new-pool scout briefs

---
Data by Coingecko API (coingecko.com). Built during the Long Tail hackathon (Dec 2026).
