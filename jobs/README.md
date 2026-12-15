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

## Chain them into a daily run

If an agent run against your repository can produce an artifact, that same run can go on a schedule, and you can chain
runs together. You don't need a long prompt to do it. Tell your agent, in plain language, what needs to happen every
weekday and in what order, and save that as a job in `10-skills/jobs/`. For example:

> Every weekday at 8:30: sweep the code repository, then the work management system, then check both against the
> record for drift. Then run the intake scan and draft the morning brief. At 9:00, refresh the dashboard with the brief,
> the stand-up talking points and the proposed work-item changes, and log the run.

Leave a little slack between the sweeps and the dashboard refresh so every step has landed. Each step keeps its own
rules: the sweeps only read, and anything that would change the record waits in a readback for approval.

**Rules collect. AI proposes. People approve.** Use plain automation to move files and sweep systems; use the agent
where judgment is needed; keep every change to the record behind a readback.
