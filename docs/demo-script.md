# 🎬 Script Video Demo — Token DD Agent (3 menit)

## Persiapan (sebelum rekam)
- Buka https://marco-wrestling-names-liberal.trycloudflare.com (cek dulu masih live)
- Browser fullscreen (F11), zoom 100%
- Phantom: **jangan** connect dari awal — biar keliatan prosesnya
- Tab lain: Solscan + GitHub repo (untuk closing)
- Rekam: OBS / Loom, mic ON, tempat sepi

---

## [0:00–0:20] HOOK — masalahnya

**Rekaman:** halaman awal Token DD Agent.

> "Every day, tens of thousands of new tokens launch on Solana — and most of them are traps. Doing due diligence on even one token means jumping between price sites, pool explorers, and scanner tools, and hoping you don't get fooled by a screenshot.
>
> This is **Token DD Agent** — type a ticker or a mint address, and in seconds you get a due-diligence report where **every single number is grounded**: it links back to the exact Coingecko API data behind it."

**Klik chip `BONK`.**

---

## [0:20–1:00] DEMO INTI — report & grounded data

**Rekaman:** kartu hasil BONK. Scroll pelan dari atas ke bawah.

> "Here's BONK. The agent resolved the ticker to its Solana mint automatically, pulled the **on-chain token profile** — price, FDV, supply — the **top liquidity pools** with reserves and 24-hour volume, plus market data and a 7-day chart.
>
> And notice — every figure has this arrow. Click it, and it opens the source: the Coingecko Onchain endpoint, the GeckoTerminal pool page, Solscan. Nothing here is invented. This is the track lens: **answers grounded in data**."

**Klik satu link sumber (tunjukin tab GeckoTerminal/Solscan kebuka), balik ke app.**

---

## [1:00–1:30] RISK FLAGS — agent yang "acts reliably"

**Rekaman:** section Risk Flags di bawah kartu.

> "The agent doesn't just display data — it **judges** it. Here, each pool reserve is checked against a liquidity threshold, volume-to-market-cap against a turnover threshold. For BONK, no red flags.
>
> But watch what happens with a random low-liquidity token."

**Ketik/mint address token kecil atau kosong → tunjukin flag ⚠️ Thin liquidity / No DEX pools.** *(Siapin 1 address token kecil sebelum rekam — tes dulu, catat hasilnya.)*

---

## [1:30–2:20] SOLANA MOMENT — wallet + pin on-chain

**Rekaman:** balik ke BONK, scroll ke tombol Pin.

> "And here's the Solana-native part. I connect my Phantom wallet…"

**Klik Connect Phantom → approve popup.**

> "…and now I can **pin this DD on Solana**. This signs a real mainnet transaction to the SPL Memo program, writing the DD summary on-chain — a permanent, publicly verifiable record that I checked this token at this moment."

**Klik 📌 Pin this DD → approve di Phantom → tunjukin signature.**

**Buka tab Solscan dengan signature** (siapin link sebelum rekam): "…and here it is, verifiable on Solscan."

*(Jika tx gagal pas rekam: tetap tunjukin popup Phantom, lalu potong/klip — atau pakai signature yang udah sukses sebelumnya.)*

---

## [2:20–2:50] TECH STACK — 15 detik credibility

**Rekaman:** scroll GitHub repo README.

> "Under the hood: a FastAPI agent pipeline on the **Coingecko API** — onchain token data, pools, market data, market chart — and a light vanilla-JS frontend. The Coingecko key stays in an ignored dot-env; every data section in the README documents exactly which endpoints power which feature."

---

## [2:50–3:00] CLOSING

> "Token DD Agent — grounded due diligence for the long tail of Solana. Built with Coingecko API for the Long Tail hackathon. Thanks for watching!"

**Rekaman:** kembali ke halaman utama + logo.

---

## Checklist pas rekam
- [ ] Siapin 1 address token low-liquidity buat scene flags
- [ ] Siapin link Solscan signature pin yang udah sukses
- [ ] Cek tunnel live sebelum rekam
- [ ] Total dialog pas ~2:40, sisakan buffer
- [ ] Upload ke YouTube (unlisted boleh, link musti viewable) atau Loom
