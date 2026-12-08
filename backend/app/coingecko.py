"""Coingecko data layer. Works keyless on public API; auto-upgrades to Pro when CG_API_KEY is set."""
import os
import time
import httpx

# load backend/.env if present
_env = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
if os.path.exists(_env):
    for line in open(_env):
        k, _, v = line.strip().partition("=")
        if k and v and k not in os.environ:
            os.environ[k] = v

PUBLIC_BASE = "https://api.coingecko.com/api/v3"
PRO_BASE = "https://pro-api.coingecko.com/api/v3"

ATTRIBUTION = "Data by Coingecko API (coingecko.com)"

def _base():
    return (PRO_BASE, {"x-cg-pro-api-key": os.environ["CG_API_KEY"]}) if os.environ.get("CG_API_KEY") else (PUBLIC_BASE, {})

client = httpx.Client(timeout=30)

_last_call = 0.0
def _throttle(min_gap: float = 1.2):
    global _last_call
    wait = _last_call + min_gap - time.time()
    if wait > 0:
        time.sleep(wait)
    _last_call = time.time()

def cg_get(path: str, params: dict | None = None, retries: int = 3) -> dict:
    base, headers = _base()
    url = f"{base}{path}"
    for attempt in range(retries):
        _throttle()
        r = client.get(url, params=params, headers=headers)
        if r.status_code == 200:
            return r.json()
        if r.status_code in (429, 500, 502, 503, 504) and attempt < retries - 1:
            time.sleep(2 ** attempt * 2)
            continue
        r.raise_for_status()
    return {}
