"""Build dashboard.html from dashboard.json and the template. Usage:
   python build.py path/to/dashboard.json path/to/dashboard-template.html path/to/dashboard.html
Agents without Python can do the same by hand: replace the line __DASHBOARD_JSON__ in the template with the JSON,
escaping every "</" as "<\\/"."""
import json, sys
src, tpl, out = sys.argv[1:4]
data = json.load(open(src, encoding="utf-8"))
html = open(tpl, encoding="utf-8").read()
assert html.count("__DASHBOARD_JSON__") == 1, "template must contain __DASHBOARD_JSON__ once"
name = (data.get("meta") or {}).get("name") or "Program"
html = html.replace("<title>Program dashboard</title>", f"<title>{name} · Program dashboard</title>")
html = html.replace("__DASHBOARD_JSON__", json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/"))
open(out, "w", encoding="utf-8").write(html)
print("wrote", out)
