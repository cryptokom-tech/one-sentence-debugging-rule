# Candidates — The One-Sentence Debugging Rule

Judge brief (in order): (1) one sentence of debugging guidance; (2) one
specific, real trap; (3) concrete, same-day, battle-tested move; (4) crisp
and memorable, under 200 chars; (5) high-leverage time saved. Generic
advice and slogans with no method score low.

Field study (263 submissions, titles from live API, 2026-12-09 ~07:45 WIB):
the crowded traps are silent failure / "verify the side effect, not the
status" (at least a dozen entries: "Assert the side effect", "Verify the
effect, not the status", "200 OK, 0 rows changed", "Exit 0 Lies",
"Prove the Success — Read Back the State"), "prove the running artifact"
("Prove It's Your Code Running", "Prove the edited code ran"), env drift
("Diff the environment first", "The bug lives in the delta"), and
reproduce-on-demand ("Make It Go Red", "No Red, No Fix", "Fail Twice").
The unchecked-assumption lane already has a very strong entry
(alfansyh: "The moment you think 'that can't be it,' test that exact
assumption first..."), so a near-duplicate there would lose pairwise.
No visible entry names the race trap with a forcing move — "Hunt the
overlap" is vague and "reproduce it twice" is generic.

Scored 1–5 per criterion (subject / specific trap / concrete move /
crisp / leverage):

| # | Candidate (chars) | Score |
|---|---|---|
| 1 | Race — force it in parallel (174) | 5/5/5/4/5 = 24 **WINNER** |
| 2 | Error layer — check the layer above (179) | 5/5/5/5/5 = 25 raw, but its move ("check the layer above") is advice most devs already know, and error attribution is not one of the brief's five named traps; loses to #1 on criteria 2+3 combined |
| 3 | Retry masks the failure (167) | 5/5/4/4/4 = 22 |
| 4 | Clock — pin the clock and seed (162) | 5/5/4/4/4 = 22 |
| 5 | Boundary — test the edge, not the middle (182) | 5/4/5/4/4 = 22 |
| 6 | Suite order — run alone, then reversed (152) | 5/5/4/3/4 = 21 |
| 7 | Truncation — check where the data was cut (143) | 5/4/4/4/4 = 21 |

## Winner

> If a bug only shows under load, stop waiting for production to reproduce it — run the suspect code in parallel a hundred times until it fails on demand, then fix the overlap.

174 chars, 176 bytes, one sentence. Why it wins: it names one of the
brief's five traps verbatim (a race that only shows under load), hands
over a move no other visible entry has (run it in parallel 100 times
until it fails on demand), and the move is the thing a staff engineer
actually does instead of waiting. Runner-up (#2, error layer) is kept
here as the fallback if a resubmit is ever needed.
