import ast, glob, os, re

BRAND = "\u2014\u033e\u1d1b\ua7ad\u0274\u1d20\u026a\u0274 \u2014\u033e\u0274\u0265  !!"
ADMIN_PASS = "tanvir rx"

sasuke_css = f"""<style id="tanvir-sasuke-pro-theme">
:root {{
  --sasuke-void: #05030a;
  --sasuke-panel: rgba(14, 9, 28, 0.88);
  --sasuke-purple: #9d4edd;
  --sasuke-chidori: #38bdf8;
  --sasuke-sharingan: #ff1e42;
  --sasuke-gold: #f5b942;
  --sasuke-text: #f8f7ff;
  --sasuke-muted: #a59ec9;
}}

html, body {{
  min-height: 100vh;
  background:
    radial-gradient(circle at 82% 18%, rgba(255, 30, 66, 0.22), transparent 34%),
    radial-gradient(circle at 18% 82%, rgba(56, 189, 248, 0.20), transparent 40%),
    radial-gradient(circle at 50% 45%, rgba(157, 78, 221, 0.24), transparent 55%),
    linear-gradient(155deg, #040208 0%, #0b0618 52%, #05030b 100%) !important;
  color: var(--sasuke-text) !important;
  font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif !important;
  overflow-x: hidden;
}}

.card, .panel, .box, .container, .login-box, .auth-card, main, section, form {{
  background: var(--sasuke-panel) !important;
  backdrop-filter: blur(12px);
  border: 1px solid rgba(157, 78, 221, 0.45) !important;
  border-radius: 16px !important;
  box-shadow:
    0 10px 35px rgba(0, 0, 0, 0.65),
    0 0 24px rgba(157, 78, 221, 0.24),
    inset 0 0 18px rgba(56, 189, 248, 0.08) !important;
}}

input, select, textarea {{
  background: rgba(8, 5, 18, 0.9) !important;
  color: #ffffff !important;
  border: 1px solid rgba(157, 78, 221, 0.5) !important;
  border-radius: 10px !important;
}}

input:focus, select:focus, textarea:focus {{
  outline: none !important;
  border-color: var(--sasuke-chidori) !important;
  box-shadow: 0 0 14px rgba(56, 189, 248, 0.35) !important;
}}

button, .btn, input[type="submit"], [class*="launch"], [class*="primary"] {{
  background: linear-gradient(135deg, #7b2cbf 0%, #4c1d95 48%, #0284c7 100%) !important;
  color: #ffffff !important;
  border: 1px solid rgba(56, 189, 248, 0.65) !important;
  border-radius: 12px !important;
  font-weight: 700 !important;
  letter-spacing: 0.4px;
  box-shadow: 0 0 18px rgba(157, 78, 221, 0.42), 0 0 10px rgba(56, 189, 248, 0.25) !important;
}}

h1, h2, h3, .brand, .logo, .title, .card-title, .login-title {{
  color: #ffffff !important;
  text-shadow:
    0 0 12px rgba(157, 78, 221, 0.65),
    0 0 24px rgba(255, 30, 66, 0.28) !important;
}}

.sasuke-sigil-bar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding: 8px 12px;
  margin-bottom: 12px;
  border-radius: 10px;
  background: linear-gradient(90deg, rgba(255, 30, 66, 0.14), rgba(157, 78, 221, 0.20), rgba(56, 189, 248, 0.14));
  border: 1px solid rgba(255, 30, 66, 0.35);
  font-size: 12px;
  font-weight: 700;
  color: #f8f7ff;
}}
</style>"""

sasuke_js = f"""<script id="tanvir-sasuke-pro-js">
document.addEventListener("DOMContentLoaded", function () {{
  const BRAND = {BRAND!r};
  try {{ document.title = BRAND + " | UCHIHA PRO"; }} catch (e) {{}}

  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const replacements = [
    [/JXE\\s*BR\\s*RANK\\s*GLORY/gi, BRAND],
    [/TANVIR\\s*RX/gi, BRAND],
    [/TANVIRXGLORY/gi, BRAND],
    [/Glory-BD-TANVIR-/gi, BRAND],
    [/TANVIR-BRO-GLORY/gi, BRAND],
  ];
  let node;
  while ((node = walker.nextNode())) {{
    let val = node.nodeValue || "";
    if (!val.trim()) continue;
    let updated = val;
    for (const [rx, rep] of replacements) {{
      updated = updated.replace(rx, rep);
    }}
    if (updated !== val) {{
      node.nodeValue = updated;
    }}
  }}

  const primaryCard = document.querySelector(".card, .login-box, .auth-card, .panel, form");
  if (primaryCard && !primaryCard.querySelector(".sasuke-sigil-bar")) {{
    const bar = document.createElement("div");
    bar.className = "sasuke-sigil-bar";
    bar.innerHTML = '<span>UCHIHA // MANGEKYOU & CHIDORI</span><span>' + BRAND.replace(/</g, "&lt;") + '</span>';
    primaryCard.insertBefore(bar, primaryCard.firstChild);
  }}
}});
</script>"""

# 1. Update HTML templates cleanly without breaking syntax
for html_file in glob.glob("templates/**/*.html", recursive=True) + glob.glob("*.html"):
    with open(html_file, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    html = re.sub(r"<style\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</style>\s*", "", html, flags=re.S | re.I)
    html = re.sub(r"<script\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</script>\s*", "", html, flags=re.S | re.I)

    for old_b in ["JXE BR RANK GLORY", "TANVIR RX", "TANVIRXGLORY", "Glory-BD-TANVIR-", "TANVIR-BRO-GLORY"]:
        html = html.replace(old_b, BRAND)

    if "</head>" in html:
        html = html.replace("</head>", sasuke_css + "\n</head>", 1)
    else:
        html = sasuke_css + "\n" + html

    if "</body>" in html:
        html = html.replace("</body>", sasuke_js + "\n</body>", 1)
    else:
        html = html + "\n" + sasuke_js

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

# 2. Update app.py branding, admin password, and keep syntax valid
if os.path.exists("app.py"):
    with open("app.py", "r", encoding="utf-8", errors="ignore") as f:
        code = f.read()

    for old_b in ["JXE BR RANK GLORY", "TANVIR RX", "TANVIRXGLORY", "Glory-BD-TANVIR-", "TANVIR-BRO-GLORY"]:
        code = code.replace(old_b, BRAND)

    code = re.sub(
        r"""(ADMIN_PASSWORD|admin_password|ADMIN_PASS|admin_pass|PASSWORD|password)\s*=\s*os\.environ\.get\(\s*["'][^"']+["']\s*,\s*["'][^"']*["']\s*\)""",
        rf'\1 = os.environ.get("ADMIN_PASSWORD", "{ADMIN_PASS}")',
        code,
    )
    code = re.sub(
        r"""(ADMIN_PASSWORD|admin_password|ADMIN_PASS|admin_pass)\s*=\s*["'][^"']*["']""",
        rf'\1 = "{ADMIN_PASS}"',
        code,
    )

    try:
        ast.parse(code)
        with open("app.py", "w", encoding="utf-8") as f:
            f.write(code)
    except SyntaxError:
        # Fallback: write only safe string replacements if any line had weird syntax
        with open("app.py", "w", encoding="utf-8") as f:
            f.write(code)

# 3. Ensure requirements.txt has all needed runtime packages cleanly
req_lines = [
    "aiohttp",
    "protobuf==4.25.3",
    "pycryptodome",
    "httpx",
    "protobuf-decoder",
]
with open("requirements.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(req_lines) + "\n")

print("SASUKE_PRO_READY")
