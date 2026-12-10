# Scheduled jobs

Each file here is a **standalone prompt**: paste it into whatever runs schedules for you (your AI tool's scheduled
tasks, Power Automate calling an agent, a cron job running a command-line agent) and fill in the `{{placeholders}}`.
During setup, the agent copies the jobs you chose into your repository's `10-skills/jobs/` and fills them in.

| Job | Suggested time | Reads | Produces | Writes to the record? |
|---|---|---|---|---|
| `morning-brief.md` | Weekdays, before the first meeting | Intake, yesterday's log, open actions, work items | A short brief for the delivery lead | No. It only proposes. |
| `intake-scan.md` | Weekdays, early morning | New files in `00-intake/` | A readback waiting for approval | No. Writes happen when an approver replies. |
| `drift-check.md` | Daily or weekly | Work item mirror, the work system, plan dates | A list of mismatches | No. It only proposes. |
| `weekly-report.md` | Weekly, before the leadership update | The RIDAC log, plan, log, metrics | A draft status for review | Only the draft, in `08-reporting/`, marked DRAFT |

**Rules collect. AI proposes. People approve.** Use plain automation to move files and sweep systems; use the agent
where judgment is needed; keep every change to the record behind a readback.
