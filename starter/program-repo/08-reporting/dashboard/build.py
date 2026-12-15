"""Build or refresh dashboard.html from dashboard.json. Use this instead of editing the HTML by hand.

First build, from the template:
   python build.py dashboard.json dashboard-template.html dashboard.html
Refresh an existing dashboard (replaces only the JSON inside its <script type="application/json" id="ctx"> block):
   python build.py dashboard.json dashboard.html

The script checks the JSON before writing and checks the page after, and leaves the old file untouched if either
check fails. Agents without Python can do the same by hand: replace only the JSON inside the ctx block (or the line
__DASHBOARD_JSON__ in the template), escaping every "</" as "<\\/", and change nothing else in the file."""
import json, os, re, sys

CTX = re.compile(r'(^<script type="application/json" id="ctx">\n)(.*?)(\n</script>)', re.S | re.M)

def payload(data):
    return json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")

def main(args):
    if len(args) not in (2, 3):
        sys.exit(__doc__)
    src, out = args[0], args[-1]
    data = json.load(open(src, encoding="utf-8"))          # fails here, before anything is written, if the JSON is bad
    if len(args) == 3:                                     # first build from the template
        html = open(args[1], encoding="utf-8").read()
        if html.count("__DASHBOARD_JSON__") != 1:
            sys.exit("template must contain __DASHBOARD_JSON__ exactly once")
        name = (data.get("meta") or {}).get("name") or "Program"
        html = html.replace("<title>Program dashboard</title>", f"<title>{name} · Program dashboard</title>")
        html = html.replace("__DASHBOARD_JSON__", payload(data))
    else:                                                  # refresh: swap the JSON block, keep everything else
        html = open(out, encoding="utf-8").read()
        if len(CTX.findall(html)) != 1:
            sys.exit(f"{out} must contain exactly one ctx block; rebuild it from the template instead")
        html = CTX.sub(lambda m: m.group(1) + payload(data) + m.group(3), html, count=1)
    m = CTX.search(html)                                   # check the result before saving
    if not m or json.loads(m.group(2).replace("<\\/", "</")) != data or "</html>" not in html:
        sys.exit("check failed; nothing was written")
    tmp = out + ".tmp"
    open(tmp, "w", encoding="utf-8").write(html)
    os.replace(tmp, out)
    print("wrote", out)

if __name__ == "__main__":
    main(sys.argv[1:])
