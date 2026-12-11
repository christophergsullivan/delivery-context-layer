# Principles

These hold whatever tool, location or framework a team uses. The setup procedure, the starter repository and the
scheduled jobs all follow them.

1. **The context is the asset.** AI tools change every few months. The record of what the team decided, owns, risks
   and plans is the part that compounds. Keep it in plain files, outside any one tool.
2. **Agent-first, human-friendly.** The repository is shaped for agents to read and write reliably: predictable folders,
   markdown tables, stable IDs. A few files (README, status, dashboard) are written for people.
3. **Decide who writes, up front.** Three decisions: who approves what goes on the record, who holds the pen (which
   people, through which tools), and how changes get in (one front door: the intake folder and a readback).
4. **Instructions are not permissions.** `AGENTS.md` shapes how agents behave. Only the location's permissions decide
   who can actually write. Set both, and say which one enforces access.
5. **Read back before you write.** The agent compares new material with what the repository already holds, proposes
   each change as NEW or UPDATE with its source, and writes nothing until an approver replies.
6. **Log every write and every hold**, with its source, in a dated log file. The log is the audit trail.
7. **Rules collect. AI proposes. People approve.** Use plain automation to gather files and sweep systems. Use AI where
   judgment is needed. Nothing scheduled writes to the record without a person's approval.
8. **Never invent.** An unknown becomes an open question with an owner. No guessed names, dates or numbers.
9. **Every fact carries a source.** Traceable facts make a probabilistic system's answers more reliable, and they make
   the record inspectable. Keep references short so the record stays readable.
10. **Heard isn't confirmed.** A relayed answer stays open until the person who can speak to it with authority
    confirms it. Assign certainty before you close anything.
11. **Reread before you recommend.** Stale context reopens closed decisions. The agent rereads the live record on every
    run and treats new material as a claim to check, not the current truth.
12. **Two front doors, one process.** Drop a file into intake, or hand it to your agent in a governed session. Either
    way it's saved with its provenance and read back before anything is written.
13. **No secrets in the repository.** Never store passwords, tokens, keys or personal data the organization's rules
   keep out.
14. **One shape that works, not a standard.** The starter structure is a starting point. Rename, merge or drop folders to
    fit the team's own language. Don't score setups or push every team to the most elaborate version.
