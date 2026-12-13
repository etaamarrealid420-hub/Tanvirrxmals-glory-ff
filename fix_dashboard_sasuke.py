import glob, os, re

BRAND = "\u2014\u033e\u1d1b\ua7ad\u0274\u1d20\u026a\u2014 \u2014\u033e\u0274\u0265  !!"

pro_css = """<style id="tanvir-sasuke-ultra-pro">
:root {
  --void-bg: #040308;
  --card-surface: rgba(13, 9, 26, 0.90);
  --card-surface-2: rgba(19, 12, 36, 0.92);
  --purple-neon: #a855f7;
  --crimson-neon: #ff1e42;
  --chidori-neon: #22d3ee;
  --gold-accent: #fbbf24;
}

html, body {
  min-height: 100vh !important;
  background:
    radial-gradient(circle at 85% 15%, rgba(255, 30, 66, 0.24), transparent 34%),
    radial-gradient(circle at 15% 85%, rgba(34, 211, 238, 0.22), transparent 38%),
    radial-gradient(circle at 50% 40%, rgba(168, 85, 247, 0.22), transparent 55%),
    linear-gradient(160deg, #040208 0%, #090514 50%, #040309 100%) !important;
  color: #f8fafc !important;
}

header, nav, .navbar, .topbar, .header, [class*="header"], [class*="nav"] {
  background: rgba(9, 6, 18, 0.92) !important;
  border-bottom: 1px solid rgba(168, 85, 247, 0.35) !important;
  backdrop-filter: blur(14px) !important;
}

.card, .panel, .box, .container, main, section, form,
[class*="card"], [class*="panel"], [class*="guild"], [class*="credit"] {
  background: linear-gradient(145deg, var(--card-surface-2), var(--card-surface)) !important;
  border: 1px solid rgba(168, 85, 247, 0.42) !important;
  border-radius: 16px !important;
  box-shadow:
    0 14px 36px rgba(0, 0, 0, 0.75),
    0 0 22px rgba(168, 85, 247, 0.18),
    inset 0 1px 0 rgba(255, 255, 255, 0.06) !important;
}

input, select, textarea {
  background: rgba(6, 4, 13, 0.92) !important;
  color: #ffffff !important;
  border: 1px solid rgba(168, 85, 247, 0.45) !important;
  border-radius: 10px !important;
}

button, .btn, input[type="submit"], [class*="launch"], [class*="primary"] {
  background: linear-gradient(135deg, #9333ea 0%, #4f46e5 52%, #06b6d4 100%) !important;
  color: #ffffff !important;
  border: 1px solid rgba(34, 211, 238, 0.65) !important;
  border-radius: 12px !important;
  font-weight: 700 !important;
  box-shadow: 0 0 20px rgba(147, 51, 234, 0.45), 0 0 10px rgba(34, 211, 238, 0.25) !important;
}

h1, h2, h3, h4, span, a, p, div, label {
  text-transform: none !important;
}

h1, h2, h3, .brand, .logo, .title, [class*="brand"], [class*="logo"] {
  color: #ffffff !important;
  text-shadow: 0 0 14px rgba(168, 85, 247, 0.65), 0 0 24px rgba(255, 30, 66, 0.25) !important;
}
</style>"""

pro_js = f"""<script id="tanvir-sasuke-ultra-js">
(function () {{
  const BRAND = {BRAND!r};
  const regexList = [
    /—͞ᴛꫝɴᴠɪʀ\\s*—͞ʀx\\s*!!/g,
    /—͞ᴛꫝɴᴠɪʀ\\s*—͞ʀx/g,
    /tanvir\\s*rx/gi,
    /tanvirxglory/gi,
    /jxe\\s*br\\s*rank\\s*glory/gi,
  ];

  function cleanText(str) {{
    let out = str;
    for (const rx of regexList) {{
      out = out.replace(rx, BRAND);
    }}
    return out;
  }}

  function runBrandReplace() {{
    try {{ document.title = cleanText(document.title || BRAND); }} catch (e) {{}}
    if (!document.body) return;
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {{
      const val = node.nodeValue || "";
      if (!val.trim()) continue;
      const nextVal = cleanText(val);
      if (nextVal !== val) {{
        node.nodeValue = nextVal;
      }}
    }}
  }}

  if (document.readyState === "loading") {{
    document.addEventListener("DOMContentLoaded", runBrandReplace);
  }} else {{
    runBrandReplace();
  }}

  const obs = new MutationObserver(runBrandReplace);
  const startObs = () => {{
    if (document.body) {{
      obs.observe(document.body, {{ childList: true, subtree: true, characterData: true }});
    }}
  }};
  if (document.body) startObs();
  else document.addEventListener("DOMContentLoaded", startObs);
}})();
</script>"""

# 1. Update HTML files
for html_file in glob.glob("**/*.html", recursive=True):
    if ".git/" in html_file or "__pycache__/" in html_file:
        continue
    with open(html_file, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    html = re.sub(r"<style\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</style>\s*", "", html, flags=re.S | re.I)
    html = re.sub(r"<script\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</script>\s*", "", html, flags=re.S | re.I)

    for old_b in ["TANVIR RX", "Tanvir Rx", "tanvir rx", "TANVIRXGLORY", "JXE BR RANK GLORY"]:
        html = html.replace(old_b, BRAND)

    if "</head>" in html:
        html = html.replace("</head>", pro_css + "\n</head>", 1)
    else:
        html = pro_css + "\n" + html

    if "</body>" in html:
        html = html.replace("</body>", pro_js + "\n</body>", 1)
    else:
        html = html + "\n" + pro_js

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

# 2. Update JS/TS/PY strings if brand is hardcoded there
for code_file in glob.glob("**/*.js", recursive=True) + glob.glob("**/*.py", recursive=True):
    if os.path.basename(code_file) in {"fix_dashboard_sasuke.py", "fix_sasuke_exact.py", "apply_sasuke_pro.py"}:
        continue
    if ".git/" in code_file or "__pycache__/" in code_file:
        continue
    with open(code_file, "r", encoding="utf-8", errors="ignore") as f:
        src = f.read()
    updated_src = src
    for old_b in ["TANVIR RX", "Tanvir Rx", "TANVIRXGLORY", "JXE BR RANK GLORY"]:
        updated_src = updated_src.replace(old_b, BRAND)
    if updated_src != src:
        with open(code_file, "w", encoding="utf-8") as f:
            f.write(updated_src)

print("DASHBOARD_SASUKE_UPDATED")
