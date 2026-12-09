# Internal duel — Friday 5PM hotfix commit subject

Thesis: a real-looking commit subject where one absurdly specific
production failure is fixed just in time, and the relief of the hour
(weekend/Monday/happy hour) supplies the humour — no bolted-on pun.

Rubric (judge order): sharpness /10, plausibility as a real commit
subject /10, wit from the hour /10. Gate: 1–100 chars, must name what
broke and what fixed it, few hard words.

| # | Mechanism | Candidate | Sharp | Plausible | Wit | Total |
|---|-----------|-----------|-------|-----------|-----|-------|
| 1 | Absurd specific failure | fix(search): every query returned socks; index rebuilt, weekend saved | 10 | 9 | 9 | 28 |
| 2 | Revert of innocent change | revert: one-line "cleanup" broke checkout; cleanup moved to Monday | 9 | 10 | 8 | 27 |
| 3 | Clock confusion | fix: prod thought it was Monday; clock corrected, weekend restored | 8 | 7 | 10 | 25 |
| 4 | Duplicate side-effect | fix: prod emailed every user twice; retries muted, see you Monday | 8 | 9 | 7 | 24 |
| 5 | Vanishing UI | hotfix: checkout button vanished on mobile; found it, weekend intact | 8 | 9 | 7 | 24 |
| 6 | Money scare | hotfix: payments double-charged since 4:58; dedupe on, weekend saved | 8 | 10 | 6 | 24 |
| 7 | Self-inflicted routing | fix(billing): invoices sent to ourselves; rerouted before happy hour | 8 | 9 | 7 | 24 |
| 8 | Rollback relief | fix: checkout totals rounded wrong; rounding reverted, weekend untouched | 7 | 10 | 6 | 23 |
| 9 | Session expiry | fix(auth): sessions expired at login; restored before the weekend | 6 | 10 | 5 | 21 |
| 10 | Deleted hero | fix: deploy deleted the homepage hero; restored, nobody tell Monday | 7 | 8 | 7 | 22 |
| 11 | Early cron | fix: timezone job fired 17h early; rescheduled, Friday forgiven | 7 | 8 | 7 | 22 |
| 12 | Cart self-emptying | fix: cart emptied itself at checkout; pinned down before 5pm drinks | 7 | 8 | 6 | 21 |

## Head-to-head (top 3)

- #1 vs #2: #2 is the most plausible subject in the set, but checkout
  breakage is the field's most crowded image; #1's socks are instantly
  visual, name the failure and the fix (index rebuilt) in six words,
  and "weekend saved" lands the hour without a pun. #1 wins on
  sharpness, the judge's first criterion.
- #1 vs #3: #3 has the purest hour joke, but "prod thought it was
  Monday" is vaguer about what actually broke and reads less like a
  subject a tired engineer would really commit. #1 wins on
  plausibility while keeping most of the wit.
- #2 vs #3: #2 beats #3 on plausibility; both lose to #1.

Fatal-flaw pass on the winner: "socks" must not read as random — it
doesn't; a corrupted search index returning one wrong category for
every query is a recognisable real failure, and the fix is named.
Final line (69 chars, inside 1–100):

> fix(search): every query returned socks; index rebuilt, weekend saved
