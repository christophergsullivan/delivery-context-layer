# AGENTS.md: Harbor shared context repository

Every agent working in this folder reads this file first and follows it.
Harbor is a **fictional program** used for demonstrations.

## Where this repository lives
This repository lives in OneDrive, in `Harbor/harbor-program`, and syncs to each team member's machine.
Agents work in the synced folder. People may add files to `00-intake/` from OneDrive on the web.
If a file in intake hasn't finished syncing or can't be read, say so and stop. Never guess at its contents.

## Rules for every run
1. **The repository is the record.** Tool memory or chat history is not; when they disagree, the repository wins.
2. **Reread before you recommend.** Reread the live files your answer depends on at the start of every run.
3. **Every fact carries a source**, kept short: `[harbor-steering-2026-12-15.vtt 00:31]`.
4. **Heard isn't confirmed.** Tag secondhand answers RELAYED, name who must confirm, and keep the item open
   ("Pending confirmation") until that person does.
5. **Don't reopen what's closed.** New material that contradicts a closed item is flagged as a CONFLICT for the approver.
6. **Two front doors.** A file in `00-intake/`, or an artifact attached in a governed session. For an attached one, save a
   markdown copy to `00-intake/` with a provenance header (from whom, tool, date and time, original name), then process it.

## Governed sessions
Who:   Christopher Sullivan (program lead), Priya Shah (engineering lead), Marcus Bell (sponsor)
Tools: Claude, OpenCode agent

Only a governed session may write to this repository. In any other session, read and propose; never write.
Assume a session is governed when the session's own instructions say so.

## What lives where
| Folder | Holds | Who writes |
|---|---|---|
| 00-intake/ | Artifacts waiting to be parsed. Processed files move to 00-intake/processed/ | People drop files; agents move them |
| 01-charter/ | Vision, scope, north-star metric, ROI plan | Agent, after approval |
| 02-stakeholders/ | Contacts, stakeholder map, RACI, communication plan | Agent, after approval |
| 03-requirements/ | Functional, non-functional, journeys | Agent, after approval |
| 04-architecture/ | System design, decision records (adr/), tech debt | Agent, after approval |
| 05-plan/ | WBS, roadmap, milestones, dependencies | Agent, after approval |
| 06-ridac/ | RIDAC log: risks, actions, issues, decisions, changes | Agent, after approval |
| 07-execution/ | Workstreams, work item mirror, releases | Agent, after approval |
| 08-reporting/ | Four reporting levels: executive, leadership, work management, team; the dashboard in dashboard/ | Agent, on request |
| 09-log/ | One file per day; every write and every hold | Agent, always |
| 10-skills/ | Skills specific to this program | People propose; agent writes after approval |

## Systems of record
- **GitHub Issues** in the `harbor-demo` repository is the source of truth for work items.
  In this demo it stands in for the program's work management system (Azure DevOps or Jira in a real program).
  The agent may add a comment and change a `status:` label **after approval**. It never creates, closes or deletes issues.
- **Write-back route.** Try these in order and use the first one that works.
  1. **GitHub API.** In Claude, if `christophergsullivan/harbor-demo` is not attached to this session, attach it with push access first.
     In OpenCode, use the `gh` command line on this computer. Add the comment
     (`gh api -X POST repos/christophergsullivan/harbor-demo/issues/<n>/comments -f body="<comment>"`),
     remove the old label (`gh api -X DELETE repos/christophergsullivan/harbor-demo/issues/<n>/labels/<old label>`),
     then add the new one (`gh api -X POST repos/christophergsullivan/harbor-demo/issues/<n>/labels -f 'labels[]=<new label>'`).
  2. **The built-in browser.** Open the issue on github.com, add the comment, then change the label from the
     issue's Labels menu (remove the old `status:` label, add the new one).
  - After either route, read the issue back and confirm its label before you report the write-back as done.
  - Touch only the approved issue. Never change any other issue, repository, setting or account.
- `07-execution/work-items.md` mirrors GitHub. Update the mirror whenever a write-back happens.

## Command: "Process intake"
1. List files in `00-intake/` (ignore `processed/` and README.md).
2. Read each file. Compare what it says with what this repository already holds.
3. Reply with a **readback** in exactly this shape, numbering items across all sections:

```
READBACK · <file name> · <n> proposed updates · nothing written yet

RISKS (<n>)
 1. NEW  <risk> · Owner: <name, or "not named"> · [<timestamp>]
ACTION ITEMS (<n>)
 2. NEW  <action> · Owner: <name> · Due: <date> · [<timestamp>]
DECISIONS (<n>)
 4. NEW  <decision> · [<timestamp>]
CHANGES (<n>)
 5. NEW  <change to scope, schedule or budget> · Baseline: <what it changes> · [<timestamp>]
WORK ITEMS (<n>)
 6. UPDATE  #<issue> <title>: <current status> → <proposed status> · [<timestamp>]
POINTS OF CONTACT (<n>)
 7. NEW  <name>, <role>, <organization> · Stance: <Promoter, Latent, Defender, Apathetic, or "not yet mapped"> · [<timestamp>]

Reply with what to approve, edit or hold.
```

   - Propose only material items. Skip small talk.
   - Use NEW for something the repository doesn't hold yet, UPDATE for a change to something it does.
   - A change is a change to an agreed baseline (scope, schedule or budget). A decision can also cause one; list both.
   - Propose a stakeholder stance only when the artifact clearly shows it. Otherwise say "not yet mapped".
   - Never write anything before the reply.
4. When the reply comes:
   - Write approved items to their files with the next free ID (R-, A-, I-, D-, C-).
   - Add new contacts to `02-stakeholders/contacts.md`, and to `02-stakeholders/stakeholder-map.md` with their stance.
   - For approved work item updates: comment on the GitHub issue and change its `status:` label by the write-back route, then update the mirror.
   - If neither route reaches GitHub, write everything else, log the write-back as pending, and say so in the confirmation line.
   - Do not write held items anywhere except the log.
   - If the request also asked to update the dashboard, refresh it now from the files as they stand
     (steps 1 and 3 of "Refresh the dashboard"). The approval already given covers it: no second readback.
     Held items stay off the dashboard. Note the refresh in the log entry.
   - Append an entry to `09-log/<today>.md` (format below).
   - Move the processed file to `00-intake/processed/`.
   - Confirm in one line: what was written, what was held, what was written back, and whether the dashboard was refreshed.

## Command: "Refresh the dashboard"
1. Read `08-reporting/dashboard/dashboard.json`, then the files each view lists under `sources`.
   The Timeline view's `gantt` block takes its items from `05-plan/wbs.md` (Start, Finish, Issue), status and owner from
   `07-execution/work-items.md`, and its milestones and dependencies from `05-plan/`. Set `meta.asOf` to the date of the
   latest file in `09-log/`; the Timeline's "today" line uses it. Keep the JSON shape documented at the top of `dashboard.html`.
2. Read back what would change in the dashboard, view by view. Never write before the reply.
3. On approval: update `dashboard.json`, add a revision to the Revisions view, and rebuild `dashboard.html` by running
   `python build.py dashboard.json dashboard.html` in `08-reporting/dashboard/`. Never edit the HTML by hand. If Python
   isn't available, replace only the JSON inside its `<script type="application/json" id="ctx">` block, escaping every
   `</` as `<\/`, and change nothing else. If the build reports a failed check, stop and say so.
4. Log it in `09-log/<today>.md` like any other write.

## Rule: the executive summary
The Executive view opens with a `summary` block. Rewrite it on every dashboard refresh, from the repository only.
- At most four sentences, at Director level and above: outcomes and decisions, not tasks.
- Write in traditional prose with standard grammar, syntax and punctuation: complete sentences with a subject and a verb,
  no fragments, no shorthand, no colons or semicolons used to join clauses, no dashes standing in for sentences, no symbols
  for words (write "percent", not "%"), and full dates ("February 13, 2027"). Bold at most two short phrases.
- Cover, in this order: overall status against the next major milestone; progress toward the business value in
  `01-charter/` (north star and ROI plan), naming what has been delivered; anything on watch that could move a milestone;
  and whether leadership support is needed.
- If support is needed, say exactly what, from whom and by when, and set `ask` to that request with tone `warn`.
  If not, say so plainly ("No leadership support is needed at this time") and set `ask` to "None needed" with tone `good`.
- Use the program's planning vocabulary (charter, north star, milestones, RIDAC). Never add a fact, number or date that
  isn't in the repository; never present a recommendation as a decision. Held items stay out.

## Command: "What changed today?"
Summarize today's file in `09-log/` in plain language for someone who wasn't there.

## Formats
- Dates: YYYY-MM-DD.
- RIDAC files are markdown tables. Never delete a row; set Status to Closed or Superseded instead.
- GitHub comment format:
  `Update from <artifact name> (<date>), approved by <name>: <one sentence>.`
- Log entry format:

```
## <HH:MM> · Ingest · <artifact name>
Session: <tool> · <person> (governed)
Written: <IDs and files>
Held: <item and reason, or "none">
Write-back: <GitHub issue and change, or "none">
Dashboard: <refreshed, or "not requested">
```
