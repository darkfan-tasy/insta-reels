# Reel metrics (Metricool, brand 7447061)
| Reel | Posted (IST) | Len | Read | Reach | Views | Avg watch | Retention | 3s rate | Saves | Shares | Comments | Likes | Followers + |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 Load Balancer | Fri 16 Oct, 18:01 | 69 s | +24h | 187 | 216 | 9.1 s (13 %) | – | 28.8 % | 2 | 0 | 2 | 4 | 0 |
| 01 Load Balancer | | | +7d | 892 | 1078 | 11.7 s (17 %) | – | 33.3 % | 23 | 3 | 2 | 27 | acct |
| 02 Caching | Fri 16 Oct, 19:52 | 74 s | +24h | 142 | 170 | 8.8 s (12 %) | – | 25.5 % | 1 | 7 | 0 | 1 | 0 |
| 02 Caching | | | +7d | 1064 | 1300 | 12.1 s (16 %) | – | 34.3 % | 35 | 16 | 0 | 32 | acct |
| 03 CAP Theorem | Thu 22 Oct, 01:02 | 69 s | ~36h | 392 | 479 | 10.9 s (16 %) | – | 30.6 % | 7 | 1 | 0 | 10 | acct |
| 03 CAP Theorem | | | +7d | | | | | | | | | | |
| 04 DB Sharding | Thu 22 Oct, 01:19 | 73 s | ~36h | 321 | 414 | 8.7 s (12 %) | – | 38.3 % | 2 | 3 | 0 | 2 | acct |
| 04 DB Sharding | | | +7d | | | | | | | | | | |
| 05 Consistent Hashing | Thu 22 Oct, 01:35 | 69 s | ~36h | 801 | 920 | 13.5 s (20 %) | – | 38.1 % | 8 | 8 | 0 | 18 | acct |
| 05 Consistent Hashing | | | +7d | | | | | | | | | | |
| 06 Rate Limiting | Fri 23 Oct, ~13:55 | 73 s | +24h | | | | | | | | | | |
| 06 Rate Limiting | | | +7d | | | | | | | | | | |

Followers + is per account, not per reel ("acct"): Metricool followers 23 (16 Oct) -> 32 (17-18) -> 31 (19-20) -> 41 (21-22 Oct batch).
Account reach by day (UTC dates): 16: 664 · 17: 1133 · 18: 37 · 19: 3 · 20: 2 · 21: 806 · 22: 651 -> a reel's push lasts ~48 h, then reach drops to ~0 until the next post.

### +7d read (Metricool, 23 Oct 18:30 IST)
- Both 16-Oct reels grew 5-7x after the 24h read; Caching overtook LB (1064 vs 892 reach, 35 vs 23 saves = 3.3 % vs 2.6 % save rate). The same-evening pair did not visibly hurt either reel.
- 3-s view rate is up for the newer hooks (Sharding 38.3 %, Hashing 38.1 %) vs LB/Caching 33-34 %, but 6 of 10 viewers still swipe before 3 s. Avg watch stays 9-14 s on ~70 s reels (12-20 %).
- 22-Oct trio (3 reels in 33 min at ~1 AM): Hashing (posted last) got 2x the reach of the other two. One batch shares one push window, so slot, batching and topic can't be separated.
- Metricool best-time output is still the generic benchmark (identical to 16 Oct): Mon-Thu 10-11 AM, then ~6 PM.

### Early read — Reel 01 at ~2 h (IG app insights, 16 Oct 19:55)
142 views · 115 viewers · avg watch 9 s (of 69 s) · skip rate 70.2 % · likes 3 · comments 2 · saves 2 (1.6 %) · shares 0 · follows 0 · profile visits 1
100 % non-followers · sources: Reels tab 87.8 %, Explore 6.1 %, Profile 2.3 % · age 18-24 46.6 %, 25-34 43.5 %
Retention: ~100 % → ~45 % within the first ~2 s, ~20 % by ~10 s, near-flat after. Reading: hook problem (first 1-2 s), not a content problem.

### +24h read (Metricool, 17 Oct 17:50)
Retention / 3-s rate not returned by Metricool yet. Both reels hold ~9 s avg watch (only 12-13 % of a ~70 s reel) -> hook/first seconds are the bottleneck. Caching: 7 shares (fridge vs mandi analogy travels).

### +24h read, scheduled check (Metricool, 17 Oct 18:30 IST)
- 3-s view rate now returned: LB 28.8 %, Caching 25.5 % -> ~3 of 4 viewers swipe before second 3. Retention % still empty.
- Account (Metricool evolution): 16 Oct reach 326, views 386, accounts engaged 11; followers 0 (gained 0, lost 0).
- Same-evening posting (18:01 and 19:52) split one test window: Caching's lower reach (142 vs 187) is not a clean verdict on the topic.
- Caching's 7 shares with 1 like: worth checking in the IG app whether they were own shares (stories/DMs) before reading it as virality.

Reel 03 notes: new tension hook; voice = ElevenLabs eleven_v3 'Bunty' (whole take); posted ~1 AM IST (weak slot per Metricool benchmark).
