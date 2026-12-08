"""Entry for make.fun bounty u-cukimbekk-the-daily-solana-research-formula-6210d10f."""
import os
from pathlib import Path

ENTRY = '1) 00:05 UTC cron (GitHub Actions): pull SOL/DEX OHLCV+liquidity (Birdeye, DexScreener), whale flows (Helius), funding/OI (Binance), unlocks (Token Unlocks); cache JSON in S3. 2) Python/pandas 30d z-scores: flag |price|≥4%/1h, volume≥3σ, liquidity −15%/24h, whale ≥$250k, |funding|≥0.05%. 3) Claude writes a cited brief from flagged rows only; a rule engine, not the LLM, sets severity. 4) Telegram: P1 instant, P2 hourly digest; dedupe key=token+signal, 6h cooldown, re-alert only if it worsens 50%. 5) Backoff retries, stale banner if source >15m old, dead-man alert on missed run; cap $1/day.'

def main() -> None:
    assert 1 <= len(ENTRY) <= 600 and ENTRY.strip()  # gate: 1-600 chars
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out / 'entry.txt'}")

if __name__ == "__main__":
    main()
