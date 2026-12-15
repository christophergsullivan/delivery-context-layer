# Dashboard
If a dashboard was requested, the setup agent builds `dashboard.json` and `dashboard.html` here from the kit's
`dashboard/` folder. Open `dashboard.html` in a browser. Ask your agent to "Refresh the dashboard" to update it.
`build.py` does the refresh: `python build.py dashboard.json dashboard.html`. Keep it in this folder.
