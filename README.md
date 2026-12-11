# delivery-context-layer

**Set up a shared, durable context repository for your program, project or team, with your own AI agent, in about
30 minutes.**

AI tools change every few months. What your team decided, owns, risks and plans shouldn't live inside any one of them.
This kit helps you put that record in plain files, in a place your whole team can reach, with clear rules about who
writes and how new information gets in. Any AI tool can then read it and, with your approval, keep it current.

> Companion to the talk *Durable, Shared Context Layers for Agentic Delivery* (TPM Live, December 17, 2026).
> It shows one shape that works, not a standard. Adapt it to your team.

## Quick start

1. **Point your agent at this repository.** In Claude, Copilot, ChatGPT, OpenCode, Cursor or any agent that can read
   files or the web, say:

   > Set up my program from github.com/christophergsullivan/delivery-context-layer

   If your tool can't reach GitHub, download the zip (**Code → Download ZIP**) and attach it, or paste
   [`setup/plain-prompt.md`](setup/plain-prompt.md).

2. **Answer the question sheet.** You'll see [40 numbered questions](setup/question-sheet.md) at once: roles, stakeholders,
   where the repository lives, connections, operating rhythm, reporting rhythm. Answer in any order, typed or spoken,
   by number. Skip anything you don't know yet. The agent keeps count.

3. **Approve the readback.** The agent plays back what it heard and proposes your repository, connections, schedules and
   dashboard. Nothing is written until you approve.

Then use it: drop a meeting transcript or tracker into `00-intake/` and say **"Process intake"**, or hand it straight to
your agent in a governed session and say **"Ingest this"**. Either way you approve what lands.

## What you get

- **A baseline repository** shaped to your answers: charter, stakeholders, plan, a RIDAC log (risks, issues, decisions,
  actions, changes), execution, reporting and a daily log. See [`starter/program-repo/`](starter/program-repo/).
- **`AGENTS.md` rules** every agent follows: who may write, what lives where, which systems agents may update and how,
  and the intake-and-readback loop.
- **Connections** to your work management, code, documents and chat, each marked read-only or read-and-write with
  exact write-back rules.
- **Meeting transcripts that arrive by themselves** (optional): give your recurring Microsoft Teams meeting IDs and set
  up a Power Automate flow that drops each transcript into your intake folder. See
  [`integrations/teams-transcripts.md`](integrations/teams-transcripts.md).
- **Scheduled jobs** (optional): morning brief, intake scan, drift check, weekly report. See [`jobs/`](jobs/).
- **A dashboard** (optional): a desktop app built from your repository, with views for each reporting audience, a
  timeline, an executive summary, search and light and dark modes. See [`dashboard/`](dashboard/).

## Principles

The short version: **decide who writes, up front. Instructions aren't permissions. Read back before you write. Every
fact carries a source. Heard isn't confirmed. Reread before you recommend. Log every write. Never invent.** The long version is in [`docs/principles.md`](docs/principles.md).

## What's in this repository

| Path | What it is |
|---|---|
| `AGENTS.md` | Tells any agent pointed at this repository how to run the setup |
| `setup/` | The question sheet, the agent's setup procedure, the readback template and a paste-in prompt |
| `skill/delivery-context-layer/` | The same setup packaged as a skill, for tools that load skill folders |
| `starter/program-repo/` | The baseline repository the agent copies and shapes |
| `dashboard/` | The dashboard app template, example data and build notes |
| `integrations/` | Teams transcripts through Power Automate, and other meeting tools |
| `jobs/` | Standalone prompts for scheduled routines |
| `docs/` | Principles and framework vocabulary |
| `examples/` | A fictional program (Harbor) to look at before you start |

## Versions

Releases are tagged (`v0.1.0`, `v0.2.0` and so on) and listed in [`CHANGELOG.md`](CHANGELOG.md). To update a
repository you built earlier, point your agent at the new release and ask it to compare your `AGENTS.md` with the
starter and propose changes. It reads back before writing, like everything else here.

## Credits and license

Built by Christopher G. Sullivan. The reporting levels and planning vocabulary are shaped by the CTPM curriculum; this
kit doesn't reproduce its materials. Everything in `examples/` is fictional. MIT licensed; see [`LICENSE`](LICENSE).
