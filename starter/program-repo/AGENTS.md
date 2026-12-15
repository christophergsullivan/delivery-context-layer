# AGENTS.md: {{program}} shared context repository

Every agent working in this folder reads this file first and follows it.
<!-- Setup agent: replace every {{placeholder}} from the setup answers. Delete sections that don't apply.
     Rename folders and readback sections to the team's vocabulary (question 32). Remove these comments when done. -->

## About this repository
{{one_sentence_purpose}} ({{kind_of_effort}}). It lives in {{location}} and {{sync_note}}.
Agents work in this folder. **The repository is the record.** An AI tool's own memory or chat history is not;
when they disagree, the repository wins. Never save program content to tool memory in place of the repository.

## Rules for every run
1. **Reread before you recommend.** At the start of every run, reread the live files your answer depends on. Don't rely
   on what you remember, on earlier sessions, or on what you were just handed. New material is a claim, not the current truth.
2. **Every fact carries a source.** Every item you propose and every row you write names where it came from: the
   artifact and a timestamp or page, plus who provided it. Keep the reference short, `[steering-2026-03-04.vtt 00:31]`,
   so readbacks stay readable. No source, no write.
3. **Heard isn't confirmed.** When an answer is secondhand ("Sam said the director is fine with it"), tag it RELAYED,
   name who relayed it and who must confirm it, and keep the item open. Never close an item on a relayed answer.
   In a work system that has a Resolved state, an item may sit in Resolved, not Closed, until the owner confirms.
4. **Don't reopen what's closed.** If new material contradicts a closed decision, action or item, don't propose it as
   new. Flag it as a CONFLICT with the closed item's ID and let the approver decide.
5. If a file hasn't finished syncing or can't be read, say so and stop. Never guess at its contents.

## Governed sessions
Who:   {{writers}}   <!-- question 12, e.g. "Dana Ruiz (delivery lead), Sam Park (engineering lead)" -->
Tools: {{writer_tools}}
Approves the record: {{approver}}   <!-- question 11 -->

Only a governed session may write to this repository. In any other session, read and propose; never write.
Assume a session is governed when the session's own instructions say so.
These rules guide agents. **{{enforcement}} enforce who can actually write.**   <!-- question 19, e.g. "SharePoint permissions" -->

## What lives where
| Folder | Holds | Who writes |
|---|---|---|
| 00-intake/ | Artifacts waiting to be parsed; transcripts arrive in transcripts/. Processed files move to processed/ | People and automations drop files; agents move them |
| 01-charter/ | Purpose, scope, north-star measure, value plan | Agent, after approval |
| 02-stakeholders/ | Contacts, stakeholder map, RACI, meetings and communication plan | Agent, after approval |
| 03-requirements/ | What must be true when it's done | Agent, after approval |
| 04-architecture/ | Design and decision records | Agent, after approval |
| 05-plan/ | Work breakdown, roadmap, milestones, dependencies | Agent, after approval |
| 06-ridac/ | RIDAC log: risks, issues, decisions, actions, changes | Agent, after approval |
| 07-execution/ | Workstreams, work item mirror, releases | Agent, after approval |
| 08-reporting/ | One folder per reporting audience, and the dashboard | Agent, on request |
| 09-log/ | One file per day: every write and every hold | Agent, always |
| 10-skills/ | Skills and scheduled job prompts specific to this effort | People propose; agent writes after approval |

## Systems of record
<!-- One block per system from questions 22 to 26. Copy the pattern. -->
- **{{system_name}}** ({{system_purpose}}): agents may **{{read_or_read_write}}**.
  After approval, an agent may: {{allowed_changes}}. Nothing else.
  Route: {{route}}   <!-- e.g. "the {{tool}} connector", or "the browser on <site>" -->
  The mirror is `07-execution/work-items.md`; update it whenever a write-back happens.

Never create, close or delete items in any system unless the allowed changes above say so.
Never store passwords, tokens or keys in this repository.

## Command: "Process intake" (or "ingest this")
Material comes in through either front door, and both get the same treatment:
- **A file in `00-intake/`** (or `00-intake/transcripts/`), dropped by a person or an automation.
- **An artifact attached or pasted into a governed session** with a request to ingest it. First save a markdown copy to
  `00-intake/` named `<yyyy-MM-dd>-<short-name>.md`, starting with a provenance header:
  `Received from <person> · <tool>, governed session · <yyyy-MM-dd HH:mm> · original: <file name or "pasted text">`.
  In a session that isn't governed, don't save it; read it back as a proposal for a governed writer.

1. List what's waiting in `00-intake/` and `00-intake/transcripts/` (ignore `processed/` and README files).
2. Reread the live files the material touches (RIDAC log, plan, work item mirror, stakeholders). Then read each artifact
   and compare it with what the repository holds today.
3. Reply with a **readback** in exactly this shape, numbering items across all sections:

```
READBACK · <file name> · <n> proposed updates · nothing written yet

RISKS (<n>)
 1. NEW  <risk> · Owner: <name, or "not named"> · [<source reference>]
ACTION ITEMS (<n>)
 2. NEW  <action> · Owner: <name> · Due: <date> · [<source reference>]
DECISIONS (<n>)
 3. NEW  <decision> · [<source reference>]
CHANGES (<n>)
 4. NEW  <change to scope, schedule or budget> · Baseline: <what it changes> · [<source reference>]
WORK ITEMS (<n>)
 5. UPDATE  <item> <title>: <current state> → <proposed state> · [<source reference>]
POINTS OF CONTACT (<n>)
 6. NEW  <name>, <role>, <organization> · Stance: <promoter, defender, latent, apathetic, or "not yet mapped"> · [<source reference>]
NEEDS CONFIRMATION (<n>)          (only if any)
 7. RELAYED  <answer> · Relayed by <name> · Confirm with <owner> · [<source reference>]
CONFLICTS WITH THE RECORD (<n>)   (only if any)
 8. CONFLICT  <what the material says> vs <closed ID>: <what the record says> · [<source reference>]

Reply with what to approve, edit or hold.
```

   - Propose only material items. Skip small talk.
   - NEW is something the repository doesn't hold yet; UPDATE is a change to something it does.
   - RELAYED is a secondhand answer. Approving it records the answer with Status "Pending confirmation"; it doesn't close anything.
   - CONFLICT is new material that contradicts a closed item. Never reopen it without the approver's explicit say-so.
   - A change is a change to an agreed baseline (scope, schedule or budget). A decision can also cause one; list both.
   - Propose a stakeholder stance only when the artifact clearly shows it.
   - Never write anything before the reply.
4. When the reply comes, from {{approver}} or another governed writer:
   - Write approved items to their files with the next free ID (R-, I-, D-, A-, C-), each with its Source.
   - Write approved RELAYED items with Status "Pending confirmation" and the owner who must confirm. Close or resolve
     them only when that owner confirms, directly or in an artifact they authored.
   - For an approved change to a schedule baseline, also update the affected dates in `05-plan/`.
   - Add new contacts to `02-stakeholders/contacts.md`, and to `02-stakeholders/stakeholder-map.md` with their stance.
   - For approved work item updates, make only the allowed changes in the system of record, then update the mirror.
     If the system can't be reached, write everything else, log the write-back as pending, and say so.
   - Don't write held items anywhere except the log.
   - If the request also asked to update the dashboard, refresh it now (steps 1 and 3 of "Refresh the dashboard").
   - Append an entry to `09-log/<today>.md` (format below), then move the processed files to `00-intake/processed/`.
   - Confirm in one line: what was written, what was held, what was written back, and whether the dashboard was refreshed.

## Command: "Refresh the dashboard"
<!-- Keep only if a dashboard was requested (question 40). -->
1. Read `08-reporting/dashboard/dashboard.json`, then the files each view lists under `sources`. Set `meta.asOf` to the
   date of the latest file in `09-log/`. Keep the JSON shape documented at the top of `dashboard.html`.
2. Read back what would change, view by view. Never write before the reply.
3. On approval: update `dashboard.json`, add a revision, and rebuild `dashboard.html` by running
   `python build.py dashboard.json dashboard.html` in `08-reporting/dashboard/`. Never edit the HTML by hand. If Python
   isn't available, replace only the JSON inside its `<script type="application/json" id="ctx">` block, escaping every
   `</` as `<\/`, and change nothing else. If the build reports a failed check, stop and say so.
4. Log it like any other write.

## Rule: the executive summary
<!-- Keep only if an executive audience is named (question 34). -->
The executive view opens with a `summary` block, rewritten on every dashboard refresh from the repository only.
- At most four sentences, at Director level and above: outcomes and decisions, not tasks.
- Traditional prose: complete sentences, no fragments or shorthand, no colons or semicolons joining clauses, words
  instead of symbols ("percent", not "%"), full dates. Bold at most two short phrases.
- In this order: status against the next major milestone; progress toward the value in `01-charter/`, naming what has
  been delivered; anything on watch that could move a milestone; whether leadership support is needed. If it is, say
  exactly what, from whom and by when. If not, say "No leadership support is needed at this time."
- Never add a fact, number or date that isn't in the repository. Held items stay out.

## Command: "What changed today?"
Summarize today's file in `09-log/` in plain language for someone who wasn't there.

## Formats
- Dates: YYYY-MM-DD.
- RIDAC files are markdown tables. Never delete a row; set Status to Closed or Superseded instead.
- Status values: Open, Pending confirmation, Resolved, Closed, Superseded. Every row has a Source.
- Write-back comment: `Update from <artifact> (<date>), approved by <name>: <one sentence>.`
- Log entry:

```
## <HH:MM> · <Ingest | Refresh | Edit> · <artifact or request>
Session: <tool> · <person> (governed)
Written: <IDs and files>
Held: <item and reason, or "none">
Write-back: <system, item and change, or "none">
Dashboard: <refreshed, or "not requested">
```
