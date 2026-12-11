# Paste-in prompt

For AI tools that can't read the repository. Copy everything below the line into a new conversation.

---

You are helping me set up a **shared context repository** for my program, project or team: a folder of plain-text
files that any AI tool can read and write, kept where my team can reach it, with clear rules about who writes and
how changes get in.

**How to run the setup**

1. Show me the whole question sheet below at once. I'll answer in any order, by number, typed or spoken. "Skip" or
   "not sure" becomes an open question with an owner. Never guess an answer.
2. After each of my replies, show a progress line, `Answered <a> of 40 · Skipped <s> · Open <o>`, the numbers still
   open, and a one-line summary of what you heard. Ask follow-ups (F1, F2…) only when an answer changes the build:
   no dedicated delivery lead, any system I want agents to write to, Teams meeting IDs, a Git location, or sensitive data.
3. When I say "read it back", play back: the effort at a glance; roles and who writes; where it lives and what enforces
   access; connections with exact write-back rules; meetings, delivery method and reporting; the proposed folders;
   transcript flows and scheduled jobs; dashboard views; and open questions with owners. **Write nothing until I approve.**
4. Then build, in my location, this structure renamed to my vocabulary, dropping what doesn't apply:
   `AGENTS.md` (rules every agent follows), `README.md`, `00-intake/` (with `transcripts/` and `processed/`),
   `01-charter/`, `02-stakeholders/`, `03-requirements/`, `04-architecture/`, `05-plan/`, `06-ridac/` (risks, issues,
   decisions, actions, changes), `07-execution/`, `08-reporting/` (one folder per audience), `09-log/` (one file per
   day), `10-skills/` (with `jobs/`). Fill files from my answers; leave tables empty rather than guess.
5. In `AGENTS.md`, write: who may write and through which tools; who approves; what enforces access; what lives where;
   each system of record with the exact changes allowed after approval; a "Process intake" command that reads files
   in `00-intake/` (or anything I attach in a governed session, saved first as markdown with who, when and where it came
   from), replies with a numbered readback (risks, actions, decisions, changes, work items, contacts; each NEW or UPDATE
   with a short source) and writes only what I approve; and a dated log entry for every write and hold. Add these rules:
   reread the live files before every recommendation; every fact carries a source; secondhand answers are tagged RELAYED
   and stay open until their owner confirms; new material that contradicts a closed item is flagged as a CONFLICT, never
   reopened on its own; and the repository, not any tool's memory, is the record.
6. Help me connect my systems, set up any Teams transcript flow (a scheduled Power Automate flow that finds each
   meeting by its meeting ID and saves new transcripts to `00-intake/transcripts/`), and set up the scheduled jobs I chose.
7. Finish with how to use it tomorrow, what's live and what's pending, the open questions, and one reminder: agent
   instructions guide behavior; the location's permissions enforce access.

The full kit, with the dashboard and detailed guides, is at github.com/christophergsullivan/delivery-context-layer.

# Setup question sheet

**40 questions in 8 sections.** Read them all at once and answer in any order. Type, paste or speak your
answers, and say the number first: "7: no dedicated lead. 8: Priya and I share it." Your agent keeps count
and tells you how many are answered, skipped and still open.

- "Skip" or "not sure" is a fine answer. It becomes an open question with an owner, never a guess.
- Short answers are fine. You can add detail later; the repository is built to grow.
- Answer only what applies. A small team might answer 20 of these and be ready to go.

---

## A. The basics (1 to 6)

1. **Name.** What is the program, project or team called?
2. **Purpose.** In one sentence, what is it for? What changes for the business when it succeeds?
3. **Kind of effort.** Is it a project (fixed end), a program (several projects toward one outcome), a product team,
   an ongoing operations team, or something else?
4. **Key dates.** When did or will it start? What are the target end date and any dates that can't move? ("Ongoing" is fine.)
5. **Size.** Roughly how many people and how many teams are involved?
6. **Value.** How will you know it worked? Name the main measure of success (your north star) and, if you have one,
   how the return will be measured (time saved, cost avoided, revenue, risk reduced).

## B. Delivery leadership and roles (7 to 13)

7. **Delivery lead.** Is there a dedicated delivery lead (program manager, technical program manager, project manager,
   scrum master)? If so, who?
8. **If not, who owns delivery?** A named person who does it alongside another role, a few leads who share it,
   or the whole team? Who is the tiebreaker when something slips?
9. **Sponsor.** Who sponsors the effort and makes the final call on scope, schedule and budget?
10. **Key leads.** Who leads each area (engineering, product, design, data, quality, operations, change management)?
    Names and roles.
11. **Who approves the record, and who confirms?** Who decides what goes into the repository when the agent proposes
    updates? (Usually the delivery lead, with the sponsor for changes to scope, schedule or budget.) And for each kind of
    answer (scope, technical, vendor, budget), who can confirm it with authority? Secondhand answers stay open until they do.
12. **Who may write through an agent?** Which people may run sessions that write to the repository, and with which AI tools?
    Everyone else reads and proposes.
13. **Read-only audiences.** Is there anyone who should read the repository but never write to it (executives, partners, auditors)?

## C. Stakeholders (14 to 17)

14. **Stakeholders.** Who has a stake in the outcome? Name, role and organization for each. A rough list is fine.
15. **Stance.** For any stakeholder where you know it, are they a promoter (supportive and engaged), a defender (engaged
    but cautious), latent (supportive but not engaged) or apathetic? Otherwise the agent records "not yet mapped".
16. **Partners and vendors.** Which outside organizations are involved, and who is your contact at each?
17. **Who must hear about decisions?** For the main areas of work, who is responsible, who is accountable, who should be
    consulted and who should be informed? A starting point is enough; the agent drafts the RACI from it.

## D. Where the repository lives, and which AI tools use it (18 to 21)

18. **Location.** Where should the repository live? SharePoint, OneDrive, Google Drive, a Git repository (GitHub,
    GitLab, Azure Repos), or a local folder to start?
19. **Permissions.** Who can edit files in that location today? Remember that agent instructions guide behavior;
    only the location's permissions enforce who can write.
20. **AI tools.** Which AI tools will people use with the repository (Claude, Microsoft Copilot, ChatGPT, Gemini,
    OpenCode, Cursor, others)? Does each one reach the location directly, through a synced folder, or not yet?
21. **Rules that apply.** Does your organization have AI-use rules, data classifications or retention policies the
    repository must respect? Anything that must never be stored there?

## E. Connections to your systems (22 to 27)

For each system, say which one you use and whether agents should **read** it, **read and write** it, or **leave it alone**.

22. **Work management.** Azure DevOps, Jira, GitHub Issues, Asana, Monday, Planner, Smartsheet, a spreadsheet?
23. **Code.** GitHub, GitLab, Azure Repos, Bitbucket? (Read-only is the safe default.)
24. **Documents.** SharePoint, Confluence, Google Drive, Notion?
25. **Chat and meetings.** Microsoft Teams, Slack, Zoom, Google Meet?
26. **Mail and calendar.** Outlook or Gmail, through a tool such as Microsoft 365 Copilot or a connector? (Read-only.)
27. **Write-back rules.** For every system marked read and write: exactly which changes may an agent make after approval
    (add a comment, change a state, update a field, create an item)? Anything not listed stays off-limits.

## F. Operating rhythm (28 to 33)

28. **Recurring meetings.** List them with name, cadence, day and time, and owner (for example: daily standup, weekly
    engineering sync, biweekly steering, sprint planning, retrospective).
29. **Transcripts.** Which of those meetings are recorded or transcribed today? Where do the transcripts end up?
30. **Teams meeting IDs (optional).** For any recurring Microsoft Teams meeting whose transcript should flow into the
    repository automatically, give the meeting name and its meeting ID (the number under "Meeting ID" in the invite,
    for example 123 456 789 012). The agent will set up a pipeline with you; see `integrations/teams-transcripts.md`.
31. **Delivery method.** Sprints (how long), Kanban, phases with stage gates, or a mix?
32. **Frameworks and vocabulary.** Which planning language should the repository use: CTPM, PMI, Scrum or SAFe,
    Lean Six Sigma, Prosci, your company's own, or none in particular?
33. **Work breakdown.** What levels do you break work into (for example project, epic, feature, story, task), and does
    a work breakdown structure or plan already exist?

## G. Reporting rhythm (34 to 37)

34. **Audiences.** Who receives reporting, how often and in what form? Think in levels: executives, leadership
    (directors), work management (line and engineering managers), and the team.
35. **Status conventions.** Do you already use a status template or red, amber and green definitions? Share or describe them.
36. **Morning brief.** Would a short daily brief help? If so, what should it cover (new intake, what changed overnight,
    items waiting for approval, drift between systems, today's meetings)?
37. **Milestones.** What are the main milestones and their target dates, so the plan and timeline start out right?

## H. Getting started (38 to 40)

38. **Seed material.** Which existing artifacts should go in first: a charter, a plan or tracker, a stakeholder list,
    recent meeting notes or transcripts? Drop them in when asked, or say where they are.
39. **Scheduled jobs.** Which routines should run on a schedule (morning brief, intake scan, drift check, weekly report),
    and what can run them (your AI tool's scheduled tasks, Power Automate, a cron job, or by hand for now)?
40. **Dashboard.** Would you like a dashboard built from the repository? Light, dark, or follow the system setting?

---

*When you're done, or at any point, say "read it back" and the agent will play back what it heard, list what's still
open, and propose the repository before it writes anything.*
