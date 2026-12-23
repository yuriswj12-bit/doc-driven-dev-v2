# Verification field guide

Use these as examples. All scenarios below are hypothetical.

| Change | Decisive check | What remains unproven |
| --- | --- | --- |
| Chat timestamp pushes a message | Trace bubble top and scroll position from initial render through delayed metadata. Compare long text, rapid sends and keyboard open. | A final screenshot cannot show a transient jump. |
| Saved drafts | Save a draft, restart, read it back under the same identity, verify isolation with another authorized test identity. | In-memory fixtures cannot prove persistence. |
| CSV import | Compare output rows against a known fixture, then try a missing column and a repeated upload. Check partial writes. | A happy-path import cannot prove safe retry. |
| CLI rename | Exercise both dry run and apply in a disposable folder with a collision. Compare pre/post names and contents. | A zero exit code cannot prove files survived. |

## Example handoff · CSV import
- Goal — reject duplicate submissions without losing rows.
- Baseline — example revision A, local edits in import handler. Preserve a separate theme change.
- Decision — use the existing batch identifier so a retry is recognizable.
- Evidence — hypothetical local fixture imported 3 rows, retry still showed 3. Concurrent retry untested.
- Failed attempt — client-side button disabling did not cover two tabs.
- Next — run two concurrent requests against an isolated test database and count saved rows.

## Independent review brief
Give the reviewer the desired outcome, diff, constraints and reproduction steps. Ask for a counterexample and evidence ordered by severity. Keep reviewers read-only unless given distinct write ownership. Re-run the integrated flow after changes.

## Compare workflow versions
For comparable tasks record time to first verified outcome, retries caused by missed requirements, observed token use if available and escaped defects. Keep model and task scope comparable. Mark unavailable data unknown.
