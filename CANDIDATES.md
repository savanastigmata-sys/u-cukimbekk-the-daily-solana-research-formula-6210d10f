# Candidates — The Daily Solana Research Formula

All candidates are original formulas for automating daily Solana market
research and alerting. Each must satisfy the judge brief's 5 criteria:
(1) ordered practical workflow, (2) named sources/tools + contribution,
(3) daily loop in order, (4) alerting design with thresholds/routing/
suppression, (5) real-world behaviour (rate limits, cost, missing data,
retries, fail safe + loud). Gate: 1–600 characters. Character counts
verified by command, not guessed: A 476 · B 470 · C 484 · D 487 · E 476 ·
F 473 (all ≤600, all UTF-8).

## Candidate A — Conditional-logic pipeline

06:55 UTC daily. Helius(WebSocket: whale transfers + new pairs); Birdeye(API: price, Vol, Liq); Dexscreener(new pairs); LunarCrush(sentiment). Score each token: IF Vol/MC>0.1 AND Vol_Delta_5m>2σ AND Liq/MC>0.05 THEN alert. GPT-4o-mini ranks the hits into a 5-line brief. Telegram webhook routes alerts; Hash(ID+Signal) dedups, 4h cooldown, 2-signal confirm kills noise. 429→exponential backoff+cache, retry 3x, stale data flagged never alerted, pipeline-down alert fires loud.

## Candidate B — Numbered loop

1) 06:55 UTC cron starts. 2) Helius RPC streams whale transfers and new pairs; Birdeye fetches price, volume, liquidity; Dexscreener lists fresh pairs; LunarCrush scores social sentiment. 3) Compute Vol/MC, Vol_Delta_5m vs 2σ, Liq/MC. 4) IF Vol/MC>0.1 AND Vol_Delta_5m>2σ THEN GPT-4o-mini writes a 5-line brief. 5) Telegram webhook sends it; Hash(ID+Signal) dedups, 4h cooldown, 2-signal confirm. 6) 429→backoff+cache, retry 3x, stale flagged, dead pipeline alerts loud.

## Candidate C — Alert-first design

Daily 06:55 UTC. Alert on: whale transfer >$100k (Helius), new pair Liq>$50k (Dexscreener), SOL ±5%/1h or token Vol/MC>0.1 with Vol_Delta_5m>2σ (Birdeye), sentiment <-0.6 (LunarCrush). Each hit needs 2 confirming signals; GPT-4o-mini ranks and writes a 5-line brief. Route: Telegram webhook for hits, Discord for pipeline health. Suppress: Hash(ID+Signal) dedup, 4h cooldown, min score gate. 429→exponential backoff+cache, retry 3x, stale data flagged, pipeline-down alert fires loud.

## Candidate D — Ops-hardened loop

06:55 UTC cron. Helius(whale transfers, new pairs); Birdeye(price/Vol/Liq); Dexscreener(new pairs); LunarCrush(sentiment). IF Vol/MC>0.1 AND Vol_Delta_5m>2σ AND Liq/MC>0.05 THEN GPT-4o-mini briefs 5 lines, Telegram webhook routes. Hash(ID+Signal) dedups, 4h cooldown, 2-signal confirm. Ops: 429→exponential backoff + 60s cache, API quota capped at 80%/day, retry 3x, missing data marked stale and never alerted, crash→separate loud alert + state checkpoint so the next run resumes clean.

## Candidate E — Tool(Function) compact

Run 06:55 UTC. Helius(whaleTransfers,newPairs); Birdeye(price,Vol,Liq); Dexscreener(newPairs); LunarCrush(sentiment). Score(token): IF Vol/MC>0.1 AND Vol_Delta_5m>2σ AND Liq/MC>0.05 THEN Brief(GPT-4o-mini,5 lines) AND Alert(Telegram). Suppress: Hash(ID+Signal), cooldown 4h, confirm 2 signals, min score. Guard: Backoff(429,exp)+Cache(60s), Quota(80%/day), Retry(3x), Stale(flag,no-alert), DeadPipeline(loud-alert). Quiet Sunday: same loop, zero alerts unless thresholds fire.

## Candidate F — Two-tier research desk

06:55 UTC scan, 18:00 UTC recap. Tier 1 (Helius whale transfers >$100k; Dexscreener new pairs Liq>$50k; Birdeye Vol/MC>0.1 AND Vol_Delta_5m>2σ; LunarCrush sentiment <-0.6) fires instant Telegram alerts. Tier 2: GPT-4o-mini turns Tier-1 hits into a 5-line desk brief at each run. Suppress with Hash(ID+Signal), 4h cooldown, 2-signal confirm. 429→backoff+cache, quota 80%/day, retry 3x, stale flagged, pipeline-down alert loud. No signal, no alert: silence is a valid output.
