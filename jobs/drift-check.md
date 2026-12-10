# Job: drift check

**Schedule:** {{daily_or_weekly}} at {{time}}. **Runs as:** a read-only session.

---

You are checking {{program}} for drift between the repository and the systems it mirrors. The repository is at
{{location}}. Read `AGENTS.md` first and follow it. Read and propose only.

Compare:
1. `07-execution/work-items.md` with {{work_system}}: state, owner and title for each item.
2. `05-plan/milestones.md` and `05-plan/wbs.md` dates with the work system's target dates, if it has them.
3. Open actions in `06-ridac/actions.md` that are past due with no update in `09-log/` for {{days}} days.
4. Merged code changes in {{code_system}} that don't reference a work item (if code is connected).

Report each mismatch on one line: what the repository says, what the system says, and the proposed fix. Group them as
"Update the repository" and "Check with the owner". Send the report to {{approver}} through {{delivery}}.
Write nothing. If everything matches, say "No drift."
