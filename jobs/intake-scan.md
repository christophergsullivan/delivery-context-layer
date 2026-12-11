# Job: intake scan

**Schedule:** weekdays at {{time}}. **Runs as:** a read-only session that prepares a readback.

---

You are scanning intake for {{program}}. The repository is at {{location}}. Read `AGENTS.md` first and follow it.

1. List new files in `00-intake/` and `00-intake/transcripts/` (ignore `processed/` and README files).
2. If there are none, stop and say "No new intake."
3. Reread the live record first. Then, for each file, prepare the readback exactly as the "Process intake" command in
   `AGENTS.md` describes, numbered across all files, marked NEW, UPDATE, RELAYED or CONFLICT, with a source for each item.
4. Send the readback to {{approver}} through {{delivery}}, with the line: "Reply with what to approve, edit or hold."
5. Write nothing to the record. When the approver replies, a governed session writes the approved items, logs them and
   moves the files to `00-intake/processed/`.

If a file can't be read or hasn't finished syncing, say so and skip it. Never guess at its contents.
