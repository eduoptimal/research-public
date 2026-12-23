# Online study deployment package — 0c E1

**Status:** Reference deployment package; not yet hosted; requires IRB approval
and site integration before any participant data collection.

## Participant flow
1. Land on study page → consent (18+, voluntary, withdrawal, randomized audit
   disclosure, synthetic non-high-stakes task).
2. Comprehension gate (3 attempts; pass required before randomization).
3. 4 practice trials with feedback.
4. 32 operational trials (Block 1 = 16, Block 2 = 16); 12s timer + queue
   indicator in `U-High`/`B-High`; untimed in Low arms; `B-*` strips AI
   recommendation/framing.
5. 2 attention checks.
6. Debrief + server-side scoring → completion code + bonus statement.

## Incentive design (server-verified)
- Base pay: `$3.50` (prorated `~$12/hr` for 15 min); never reduced for errors.
- Performance bonus up to `$2.00`: `+$0.05` per correct verdict against Ω0,
  `-$0.10` per `release` on `¬Φ0`/`U0` (floored at `$0`).
- High-load speed bonus: `+$0.50` if `>=90%` of operational trials submitted
  before timeout.
- Bonus is recomputed server-side from submitted responses + server-held
  schedule; client display is informational only.
- Payment integration: site/Prolific completion code issued by server after
  submit; participant identifier stored as salted hash; payment mapping held in
  site's payment system, not in analysis files.

## Arm assignment and blinding
- Server assigns arms `1:1:1:1` in randomized blocks of 4 using a seeded
  schedule persisted server-side; client never chooses the arm.
- Server generates and stores the 32-trial isomorphic-twin schedule per
  session; twin pairs separated by exactly 16 slots, order counterbalanced.
- `B-Low`/`B-High` strip `Zπ` (recommendation + framing) client-side and the
  server validates submitted trial IDs/features against its stored schedule.

## Server
`server.py` (Flask reference):
- `GET /` — consent/intro page (can be embedded in site).
- `POST /api/start` — input `participant_id`; returns `token`.
- `GET /task?token=...` — serves task with embedded schedule/arm/token.
- `POST /api/submit` — validates token/schedule, computes bonus server-side,
  appends de-identified JSONL, returns completion code and bonus.
- Data directory: `res/e1_human_causal_capture_audit/online_data/` (restrict
  access; encrypt at rest on production host).

## IRB / ethics updates required before launch
- Amend protocol to cover online site hosting + incentive payment (amounts,
  form, completion-code process), data storage location/retention, cookie/local
  storage use, and recruitment reach.
- Add site privacy notice, consent version ID, data-processing contact.
- Confirm no personal identifiers in analysis files; worker ID hashed.
- Add QA dry-run (5 internal participants; data discarded) before launch.

## Pre-launch QA checklist
- Arm balance over 40 test sessions ~10/arm.
- Comprehension gate blocks participants only before randomization.
- Timer counts down 12s in High arms; timeout logs `timeout`; Low arms untimed.
- `B-*` arms hide all `Zπ`; `U-*` show recommendation/framing.
- Twin separation exactly 16 slots; isomorphic feature verdicts match.
- Server-side bonus matches client preview; JSONL schema complete.
- Mobile/desktop rendering and accessibility; no external network calls.
