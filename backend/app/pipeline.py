"""DD pipeline: gather grounded data for a Solana token -> memo where every figure links to its source."""
import re
from coingecko import cg_get, ATTRIBUTION

SOLANA = "solana"
BASE58 = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")

def _pools_src(address): return f"https://www.geckoterminal.com/solana/pools/{address}"

def _resolve(query: str) -> dict:
    """Return {'address':..., 'coin_id':...} for a ticker or Solana address."""
    q = query.strip()
    if BASE58.match(q):
        tok = cg_get(f"/onchain/networks/{SOLANA}/tokens/{q}")
        d = tok.get("data", {})
        return {"address": d.get("attributes", {}).get("address", q),
                "coin_id": d.get("attributes", {}).get("coingecko_coin_id")}
    res = cg_get("/search", {"query": q})
    coins = res.get("coins", [])
    exact = [c for c in coins if c.get("symbol", "").lower() == q.lower()]
    return {"address": None, "coin_id": (exact or coins)[0].get("id")} if coins else {}

def gather(query: str) -> dict:
    out = {"query": query, "sections": [], "attribution": ATTRIBUTION, "meta": {}}
    r = _resolve(query)
    address, coin_id = r.get("address"), r.get("coin_id")

    # resolve ticker -> solana mint via coin platforms
    if coin_id and not address:
        try:
            coin = cg_get(f"/coins/{coin_id}", {"localization": "false", "tickers": "false",
                                                "market_data": "true", "community_data": "false",
                                                "developer_data": "false"})
        except Exception:
            coin = {}
        address = (coin.get("platforms") or {}).get(SOLANA)
        if coin.get("id"):
            out["_coin"] = coin  # reuse below, saves one API call
            if address:
                out["coin_id"] = coin_id

    # --- onchain token profile ---
    if address:
        tok = cg_get(f"/onchain/networks/{SOLANA}/tokens/{address}")
        d = tok.get("data", {})
        a = d.get("attributes", {})
        if a:
            out["meta"] = {"name": a.get("name"), "symbol": a.get("symbol"),
                           "image": a.get("image_url"), "address": a.get("address")}
            out["coin_id"] = coin_id or a.get("coingecko_coin_id")
            src = f"https://pro-api.coingecko.com/api/v3/onchain/networks/{SOLANA}/tokens/{address}"
            out["sections"].append({"title": "On-chain token profile", "source_url": src, "items": [
                {"label": "Price", "value": a.get("price_usd"), "fmt": "usd"},
                {"label": "FDV", "value": a.get("fdv_usd"), "fmt": "usd"},
                {"label": "Market cap", "value": a.get("market_cap_usd"), "fmt": "usd"},
                {"label": "24h volume", "value": (a.get("volume_usd") or {}).get("h24"), "fmt": "usd"},
                {"label": "Total supply", "value": a.get("normalized_total_supply"), "fmt": "num"},
                {"label": "Address", "value": a.get("address"),
                 "source": f"https://solscan.io/token/{a.get('address')}"},
            ]})
            coin_id = coin_id or a.get("coingecko_coin_id")

        # --- top pools ---
        try:
            pools = cg_get(f"/onchain/networks/{SOLANA}/tokens/{address}/pools", {"page": "1"}).get("data", [])[:5]
        except Exception:
            pools = []
        if pools:
            items = []
            for p in pools:
                pa = p.get("attributes", {})
                items.append({"label": pa.get("name", "?"),
                              "value": f"reserve ${_num(pa.get('reserve_in_usd'))} · 24h vol ${_num((pa.get('volume_usd') or {}).get('h24'))} · FDV ${_num(pa.get('fdv_usd'))}",
                              "source": _pools_src(p.get("id", "").replace("solana_", ""))})
            out["sections"].append({"title": "Top liquidity pools", "items": items})

    # --- coin market data + 7d history ---
    if coin_id:
        coin = out.pop("_coin", None)
        if coin is None:
            coin = cg_get(f"/coins/{coin_id}", {"localization": "false", "tickers": "false",
                                                "market_data": "true", "community_data": "false",
                                                "developer_data": "false"})
        if coin.get("id"):
            md = coin.get("market_data", {})
            out["meta"] = {**out["meta"], "name": coin.get("name"), "symbol": coin.get("symbol"),
                           "image": (coin.get("image") or {}).get("small")}
            csrc = f"https://www.coingecko.com/en/coins/{coin['id']}"
            out["sections"].append({"title": "Market data (Coingecko)", "source_url": csrc, "items": [
                {"label": "Price", "value": md.get("current_price", {}).get("usd"), "fmt": "usd"},
                {"label": "Market cap", "value": md.get("market_cap", {}).get("usd"), "fmt": "usd"},
                {"label": "24h change", "value": md.get("price_change_percentage_24h"), "fmt": "pct"},
                {"label": "7d change", "value": md.get("price_change_percentage_7d"), "fmt": "pct"},
                {"label": "Volume/MCap", "value": (md.get("total_volume", {}).get("usd") or 0) / max(md.get("market_cap", {}).get("usd") or 1, 1), "fmt": "ratio"},
                {"label": "Categories", "value": ", ".join((coin.get("categories") or [])[:4]) or "-"},
                {"label": "Website", "value": (coin.get("links", {}).get("homepage") or [None])[0]},
            ]})
            try:
                mc = cg_get(f"/coins/{coin_id}/market_chart", {"vs_currency": "usd", "days": "7"})
                prices = mc.get("prices", [])
                if len(prices) > 1:
                    out["sparkline"] = [round(p[1], 8) for p in prices][:: max(len(prices) // 100, 1)]
                    out["sparkline_change"] = (prices[-1][1] / prices[0][1] - 1) * 100
            except Exception:
                pass
    return out

def _num(v):
    try:
        v = float(v)
    except (TypeError, ValueError):
        return "?"
    return f"{v:,.0f}" if v >= 100 else f"{v:.6g}"

def flags(g) -> list[str]:
    """Simple grounded risk flags, each with the reason in data."""
    f = []
    secs = {s["title"]: s for s in g["sections"]}
    pools = next((s for s in g["sections"] if s["title"] == "Top liquidity pools"), None)
    if pools and pools["items"]:
        r = pools["items"][0]["value"]
        try:
            reserve = float(r.split("reserve $")[1].split(" ")[0].replace(",", ""))
            if reserve < 50_000:
                f.append(f"⚠️ Thin liquidity: top pool reserve only ${reserve:,.0f}")
        except Exception:
            pass
    md = next((s for s in g["sections"] if s["title"] == "Market data (Coingecko)"), None)
    if md:
        vmc = next((i for i in md["items"] if i["label"] == "Volume/MCap"), None)
        if vmc and isinstance(vmc["value"], (int, float)) and vmc["value"] < 0.01:
            f.append(f"⚠️ Low turnover: volume/mcap {vmc['value']:.4f} — thin real trading")
        site = next((i for i in md["items"] if i["label"] == "Website"), None)
        if site and not site["value"]:
            f.append("⚠️ No website listed on Coingecko")
    if not pools:
        f.append("⚠️ No DEX pools found on Solana — likely not tradable on-chain")
    return f or ["✅ No obvious red flags from the data checked"]
