# Dashboard

A desktop app built from the repository: one HTML file, no server, no dependencies. It opens in any browser,
including straight from SharePoint or OneDrive on the web.

- **Views** grouped in a left sidebar: a status view, one view per reporting audience, a timeline (Gantt), the RIDAC
  log, stakeholders, systems and access, and revisions. Each view lists the repository files it's built from.
- **Executive summary:** four sentences in plain prose, rewritten from the repository on every refresh.
- **Search** (⌘K or `/`) across views, risks, actions, people and work items.
- **Detail drawer:** click any row, bar or milestone to see where it lives and draft a change request for your agent.
  Nothing changes until a governed session approves it.
- **Light, dark or automatic**, remembered per device. Keys: `1` to `9` switch views, `T` cycles the theme, `[` collapses the sidebar.

Open `example-dashboard.html` to see it with the fictional Harbor program.

## How it's built

The agent owns `dashboard.json`. The HTML is the template with that JSON inside a
`<script type="application/json" id="ctx">` block. Nothing else in the HTML changes between refreshes.

1. The agent writes `08-reporting/dashboard/dashboard.json` from the repository, using the shape documented at the top
   of `dashboard-template.html` (block types: summary, stats, callout, table, list, kv, text, timeline, cards, tree,
   updates, gantt).
2. It builds `dashboard.html` with `python build.py dashboard.json dashboard-template.html dashboard.html`, or by hand:
   replace the line `__DASHBOARD_JSON__` with the JSON, escaping every `</` as `<\/`.
3. On later refreshes, after a readback, it runs `python build.py dashboard.json dashboard.html`. That swaps only the
   JSON inside the `ctx` block, checks the result, and leaves the old file untouched if a check fails. Agents should
   never rewrite the HTML by hand: a hand rebuild is the most common way a dashboard gets damaged.

## Making it yours

Ask your agent for changes in plain language ("add a view for the steering committee", "show vendor dependencies on
the timeline"). The agent changes the JSON, not the template. To change the look itself (colors, type), edit the theme
tokens at the top of the template's `<style>` block and rebuild.
