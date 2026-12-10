# Example: Harbor (fictional)

**Everything in this folder is invented.** Harbor is a made-up program that moves order data from a legacy system to a
cloud platform. It's the program used in the live demo, and it shows what a repository built from this kit looks like
after a few weeks of use.

| Path | What to look at |
|---|---|
| `harbor-program/AGENTS.md` | A complete set of rules: governed sessions, systems of record, the intake readback, the dashboard refresh, the executive-summary rule |
| `harbor-program/06-ridac/` | The RIDAC log as markdown tables an agent can update reliably |
| `harbor-program/05-plan/wbs.md` | A work breakdown with dates, which drives the dashboard timeline |
| `harbor-program/08-reporting/dashboard/dashboard.html` | The dashboard, built from the repository. Open it in a browser. |
| `harbor-program/09-log/` | What a log entry looks like |
| `harbor-intake-sample/harbor-steering-2026-12-15.vtt` | A steering-call transcript to try the loop with |

**Try the loop:** copy `harbor-program` somewhere, drop the sample transcript into its `00-intake/`, open the folder
with your AI tool, and say "Process intake and update the dashboard." You'll get a readback first.

Harbor's work items live in GitHub Issues in the demo, standing in for a work management system such as Azure DevOps
or Jira. That repository isn't included, so write-backs will report as pending.
