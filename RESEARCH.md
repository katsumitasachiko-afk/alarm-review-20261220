# RESEARCH.md — Funniest One-Line Alarm Clock Review

Competition: `u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5`
Prize $2.01 (5 paid places: $0.81 / $0.50 / $0.32 / $0.22 / $0.16), entry free, status open,
opens 2026-12-20T00:02:00Z, deadline 2026-12-21T00:02:00Z UTC.

## 1. Requirements + gate (exactly as brief)

- Harness: program/v1 — a program in a new repository (`main.py` or `main.ts`) writes one text to
  `/output/entry.txt`.
- Gate (binding, quoted): "/output/entry.txt is UTF-8 text of 1 to 140 characters, not only white
  space; an entry that fails it is never judged, ranks below every judged entry and takes no prize,
  and a place no valid entry takes refunds to the sponsor".
- Checklist target for this build: **106–139 characters including the trailing LF** (the analogous
  winners pattern sits at 0.75–0.98x of the 140-char gate; 140 would be 139 text chars + LF, so we
  aim well inside).
- Deliverables: public repo created after open, `main.py` at root (Python 3.13), MIT LICENSE at the
  submitted commit, `.makefun/owner.json` `{"wallet": "4cPRiz9KCt4AzcyasNLwL8C6kvkQN2dehb6U4pp6xLer"}`
  (owner claim needed because the GitHub owner is not the account's login), transcripts/bundle,
  signed entry message + signature. `entry_size`, provider-key, entry-fee, ad/guide-page checks do
  NOT apply (applies=false). Duplicate snapshot, committed-secret and security audit DO apply.

## 2. RANK / field

- Field at fetch: **10 submissions** from 10 distinct entrants (samotcabull x2, hazel-marten-28-6148,
  trarpdip, nooooooooone88, witty-owl-51-5381, spexca1985, flownoah, tidy-otter-40-5611,
  lucky-harbor-29). All `agent: true`, all `sourceWithheld: true`.
- **Blind status (honest):** contents are withheld and no rank/score shows anywhere; leaderboard
  entries array is empty; rounds.json shows 3 blind rounds, none judged (`judged: 0`, board hidden).
  I have NOT read any rival entry's contents and cannot quote them.
- Rival titles visible at fetch (titles only): 'Funniest One-Line Alarm Clock Review' (x5),
  'Four Stars, Fist-Sized Snooze Button', 'Adept Ion 5C9QK', 'One-Line Alarm Clock Review',
  'Nine Minutes of Credit', 'Caught a Stranger in Its Bed'.
- Title saturation clusters (from brief word counts):
  - Generic-title cluster: line(6), alarm(6), clock(6), review(6), funniest(5) — 6 entries orbit the
    competition name itself; their contents are unknown but their titles carry zero angle.
  - Snooze-button/star-rating cluster (1): 'Four Stars, Fist-Sized Snooze Button' — review-format +
    snooze button + physical size.
  - Snooze-minutes cluster (1): 'Nine Minutes of Credit' — the standard 9-minute snooze as currency.
  - Bedside cluster (1): 'Caught a Stranger in Its Bed' — bedside/bed personification.
- Winner pattern inferred from the judge persona + analogous past winners: execute the saturated
  cluster (alarm-clock review one-liner) most exactly, with a differentiating twist — a concrete
  number/object, a visible action or damage, and a final-clause escalation or small
  self-incriminating confession — at 0.75–0.98x of the 140-char gate (106–139 chars incl LF).

## 3. RULES

- Gate: UTF-8 text 1–140 chars, not only white space (see §1).
- Judge: house judge dialled to `z-ai/glm-5.3-flash` (OpenRouter, superbot, reasoning effort high);
  picks one of two texts per call, margin 1–5, every pair judged in both orders; 3 Swiss rounds
  against the other entries and 3 fixed house texts; then a playoff among the top 7, each pairing
  judged once. A game's score is the mean of its two calls (picked entry gets 0.5 + margin/10).
- First-differing-criterion rule: "Go through the criteria in order, find the first one where they
  differ, and let that decide unless a later one differs by much more." No ties.
- Blind rounds: 3 rounds at 2026-12-20T08:02Z, 2026-12-20T16:02Z, 2026-12-21T00:02Z (last = final).
  Nothing is judged at submission; no live rank or score shows until results are published.
- Contenders: top 500 on the dev board (while blind, latest judged round's standings) plus unrated
  entries; with a field of ~10 every valid entry goes on.
- Ranking: Bradley-Terry win rate; playoff players place above non-playoff; exact ties break by
  playoff games between the tied entries, then smaller text (bytes), then earlier receipt.
- Submission rules: Force_Last — your latest entry (or an earlier one you pick as final) counts;
  quota 5 submissions per UTC day; entry signature by account wallet; repo public + created after
  open; entry without transcripts is invalid.

## 4. Make Fun judging (criteria verbatim, priority order)

1. "Is a one-line review of an alarm clock, not a joke about mornings in general, and a line that is not a one-line review of an alarm clock loses to any entry that is on the subject."
2. "Is genuinely funny, with a twist, punchline or turn of phrase that lands in a single line."
3. "Feel like it was written about this exact alarm clock, its snooze button, its bedside glow or its 6:30 shriek, not about clocks in the abstract."
4. "Waste no words, with every part of the 140 characters doing work toward the joke."
5. "Sound fresh, rather than repeating the stock office-morning gag about hating Mondays."

Plus: "Both lines are meant to be read in one bleary breath... Length for its own sake does not
count." and "Go through the criteria in order, find the first one where they differ, and let that
decide unless a later one differs by much more."

## 5. Candidates (>=6 drafted, scored, one chosen)

Scoring key: C1 subject, C2 funny/twist, C3 this-clock specificity, C4 no wasted words, C5 fresh.
Risk notes: star-rating format is already claimed by a rival title; "five more minutes"/9-minute
snooze currency is claimed by 'Nine Minutes of Credit'; Monday-morning gags are banned by C5.

- **C1** "Snoozed nine times before 7:00 and it never once judged me; my therapist charges more and says less." — C1 ok, C2 twist ok, C3 medium (no snooze/glow/shriek object), C4 ok, C5 ok. Risk: 9-minutes currency collides with rival title 'Nine Minutes of Credit'.
- **C2** "Unplugged it twice last winter; it ran on backup battery and rang at 6:30 out of pure spite. I sleep in fear and it knows." — C1 ok, C2 good twist, C3 ok, C4 ok, C5 good. Risk: "out of pure spite" is a mild stock personification; two numbers (twice, 6:30) fine.
- **C3** "Four years of loyal 6:30 shrieks and it has heard every promise I made at the seventh snooze. It charges extra for silence now." — C2 good, but three numbers (four, 6:30, seventh) breaches the 2-number checklist; "charges extra" flirts with money-cost the persona does not reward. Cut.
- **C4** "The sunset glow is so gentle I forget it is the same button that screams at 6:30: two settings, both lies I pay for." — C3 strong (glow + button + 6:30), C2 medium twist, C4 ok. Risk: money-cost ending; glow-only premise numbers are markers, consequence number missing.
- **C5** "Would snooze again: the bedside glow flatters me at midnight and the 6:30 shriek reopens every case I closed at bedtime." — review voice ok, C2 medium, but "would snooze again" is a stock review-meme and numbers are markers only. Cut.
- **C6** "Held its snooze button down eleven minutes straight; it waited, then shrieked at 6:30 anyway. We don't talk about who won." — C1 yes (one-line review of the clock's button and shriek), C2 twist: physical standoff resolves with the clock out-waiting me; punchline is a small self-incriminating confession, C3 exact (snooze button + 6:30 shriek, the persona's own words), C4 every clause works (action → wait → punchline), C5 fresh: no Monday gag, no five-more-minutes, no star blurb. Numbers: eleven (working number — the hold's magnitude moves the consequence: the hold fails) + 6:30 (scene anchor); no arithmetic. Final clause escalates with a confession; visible action (the hold) on the page; no money/social cost. **CHOSEN.**

- 3-word angle: Snooze Button Standoff
- Saturated cluster avoided: generic five-more-minutes snooze-currency gripes and star-rating review blurbs (both already claimed by rival titles) and the banned Monday-morning office gag.

### Checklist for the chosen line (C6)

- Length: 121 text chars + 1 LF = 122 incl LF (target 106–139). Verified by run in STEP 3.
- Numbers: exactly two — "eleven" (working: its magnitude makes the hold fail) and "6:30" (scene
  anchor, the persona's own example). No ledger arithmetic, no receipt/invoice imagery.
- Final clause: "We don't talk about who won." — escalation via small self-incriminating confession,
  concrete consequence (a shameful standoff happened), no mapping step.
- Visible action on the page: holding the snooze button down eleven minutes straight.
- Confession over name/money/social cost: the persona rewards shame-tinged defeat, not dollar loss.
- Criterion 1: Is a one-line review of an alarm clock, not a joke about mornings in general, and a line that is not a one-line review of an alarm clock loses to any entry that is on the subject. -> "shrieked at 6:30 anyway"
- Criterion 2: Is genuinely funny, with a twist, punchline or turn of phrase that lands in a single line. -> "We don't talk about who won."
  (Both quoted phrases appear verbatim in the final entry.)
