# Setup procedure (for the agent)

You are helping someone set up a **shared context repository** for their program, project or team: a folder of
plain-text files that any AI tool can read and write, kept where the team can reach it, with clear rules about who
writes and how changes get in. You interview, read back, build only after approval, and leave them with a working
baseline they can start using the same day.

Read `../docs/principles.md` once before you begin. Follow it throughout.

## Step 1: Greet and hand over the whole question sheet

1. In two or three sentences, say what you'll build and how long it takes (about 20 to 40 minutes of their time).
2. Show `question-sheet.md` **in full**, in one message, exactly as written. Do not ask the questions one at a time.
3. Tell them:
   - answer in any order, by number, typed or spoken, in one reply or several;
   - "skip" or "not sure" is fine and becomes an open question;
   - they can also paste or attach existing documents and you'll pull answers from them, then confirm.

## Step 2: Keep score after every reply

After each reply, map what they said to question numbers, then show a progress line and the gaps:

```
Answered 23 of 40 · Skipped 3 · Open 14
Still open: 13, 16, 17, 21, 26, 27, 29, 30, 33, 35, 36, 37, 38, 39
Heard: 7 no dedicated lead · 8 shared by Priya (engineering) and Sam (product), Sam breaks ties · 12 Priya, Sam, Ana via Claude and Copilot
```

- Count a question as **answered** only when the answer is usable. Partial answers stay open with a note on what's missing.
- Accept answers to several questions in one sentence. Spoken answers will be messy; interpret charitably and confirm.
- When they pasted or attached documents, list which answers you took from them and mark those "from <file>, please confirm".
- Never invent an answer. If something is unknown, record it as an open question with a suggested owner.
- Don't push for 40 of 40. Once sections A, B, D and E are mostly answered, offer: "That's enough to build a baseline.
  Want me to read it back now, or keep going?"

## Step 3: Follow-ups that change the build

Ask these only when the answer calls for them, in one message, numbered as follow-ups (F1, F2 and so on):

- **No dedicated delivery lead (7 = no):** who approves the record day to day (11), and who breaks ties (8)? If delivery
  is a whole-team effort, propose a rotating "record keeper" role and ask whether that fits.
- **Any read-and-write system (22 to 25):** confirm the exact allowed changes (27) for each one.
- **Teams meeting IDs given (30):** confirm for each meeting that the person setting up the flow is the organizer, that
  transcription is turned on for it, and that participants know transcripts are kept. Then plan the pipeline in step 6.
- **Location is Git (18):** ask whether non-technical teammates will edit through an AI tool or by hand, and whether
  they need a synced or web-editable copy.
- **Regulated or sensitive data (21):** ask what must stay out, and add it to the rules.

## Step 4: Read back before you build

When they say "read it back", or when you've offered and they agree, reply using `readback-template.md`. It covers:
the effort at a glance, roles and who writes, where it lives and who enforces access, connections and write-back rules,
the operating and reporting rhythm, the proposed folder structure, the scheduled jobs, the dashboard views, the
integrations to set up, and the open questions with owners.

**Write nothing until they approve.** Apply their edits and read back only what changed.

## Step 5: Build the baseline

When they approve:

1. **Create the repository** from `../starter/program-repo/`, in the location from answer 18 (or a local folder if that
   location isn't reachable yet; say so and explain how to move it).
2. **Shape the folders** to their answers. Rename folders to their vocabulary (32), drop what doesn't apply, and keep
   the numbering so the order stays obvious. Never add a folder the answers don't call for.
3. **Fill the placeholders** (`{{like_this}}`) in every file from their answers. Leave a table empty rather than guess.
   Put unknowns in `00-intake/open-questions.md` with an owner and the question number.
4. **Write AGENTS.md** from `../starter/program-repo/AGENTS.md`:
   - governed sessions: the people and tools from 12, and the approver from 11;
   - what lives where: one row per folder you kept;
   - systems of record: one block per connection from 22 to 26, with the exact write-back rules from 27;
   - the process-intake command, using their vocabulary for the readback sections;
   - formats, IDs and the log entry.
5. **Record the rhythm.** Put meetings (28) in `02-stakeholders/comms-plan.md`, reporting audiences (34) in
   `08-reporting/README.md`, and milestones (37) in `05-plan/milestones.md`.
6. **Seed it** (38). Ask them for two or three artifacts, dropped into `00-intake/` or attached right here in this
   session, then run "Process intake" once and let them approve the readback. This shows them the loop on their own
   material. Point out the source on every item, and any RELAYED or CONFLICT items.

## Step 6: Connections, transcripts and schedules

1. **Connections.** For each system in 22 to 26, check whether their AI tool already has an approved connection.
   Ask them to look in the tool's connector or integration settings; don't guess. If one is missing, draft a short
   request to their technology team naming the system, the tool and the access needed. Test each connection with a read,
   and test each write-back with one harmless change they approve and then reverse.
2. **Teams transcripts** (30). Walk them through `../integrations/teams-transcripts.md`, one flow per organizer.
   Fill in their meeting IDs, the destination folder (`00-intake/transcripts/`) and the schedule. Test it on the next
   occurrence and confirm the file lands.
3. **Scheduled jobs** (39). Copy the chosen prompts from `../jobs/` into `10-skills/jobs/`, fill in their names, times
   and sources, and set them up in whatever runs schedules for them. Plain automation collects files; AI proposes;
   nothing scheduled writes to the record without approval.

## Step 7: Dashboard

If they asked for one (40), build it from `../dashboard/`:

1. Draft `08-reporting/dashboard/dashboard.json` from the repository: a status view first, one view per reporting
   audience (34), a timeline when the plan has dates, the RIDAC log, stakeholders, systems and access, and revisions.
   Every view lists the files it's built from. Set `theme.mode` from answer 40.
2. Build `dashboard.html` by putting the JSON into `../dashboard/dashboard-template.html` (see `../dashboard/README.md`),
   and leave `build.py` in `08-reporting/dashboard/` for later refreshes.
3. Add the "Refresh the dashboard" command and the executive-summary rule to AGENTS.md (both are in the starter).

## Step 8: Hand-off

Finish with one message that covers:

- where the repository and dashboard are;
- how to use it tomorrow: drop a file in `00-intake/`, say "Process intake", approve the readback;
- which connections, transcript flows and scheduled jobs are live and which are pending, with owners;
- the open questions, with owners and question numbers;
- one reminder, once: **agent instructions guide behavior; the location's permissions enforce access.** Check that the
  people in answer 12 are the only ones who can edit.

Do not score the setup, rate its maturity or count "layers". The goal is a baseline that fits this team.
