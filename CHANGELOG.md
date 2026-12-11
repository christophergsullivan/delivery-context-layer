# Changelog

## v0.2.0 · lessons from running it

- **Two front doors, one process.** Artifacts can come in through `00-intake/` or be attached in a governed session; the
  agent saves a markdown copy with its provenance, then reads it back the same way.
- **Every fact carries a source.** Readback items and record rows name their source, kept short so readbacks stay readable.
- **Heard isn't confirmed.** Secondhand answers are tagged RELAYED, recorded as "Pending confirmation", and never close an item.
  Setup question 11 now asks who can confirm each kind of answer.
- **Reread before you recommend.** The agent rereads the live record on every run; new material that contradicts a closed
  item is flagged as a CONFLICT instead of being reopened.
- **The repository is the record.** Tool memory never stands in for it.
- Readback gains NEEDS CONFIRMATION and CONFLICTS sections; status values now include Pending confirmation and Resolved.

## v0.1.0 · first release

- Setup: a 40-question sheet shown all at once, answered in any order by number, typed or spoken, with a running count;
  follow-ups only where answers call for them; a readback before anything is written.
- Starter repository with `AGENTS.md` rules, the intake-and-readback loop, write-back rules per system and a daily log.
- Microsoft Teams transcripts into the intake folder through Power Automate, by recurring meeting ID.
- Scheduled job prompts: morning brief, intake scan, drift check, weekly report.
- Dashboard app: views per reporting audience, timeline (Gantt), executive summary, search, detail drawer, light and dark.
- Paste-in prompt for tools that can't read the repository.
- Fictional example program (Harbor).
