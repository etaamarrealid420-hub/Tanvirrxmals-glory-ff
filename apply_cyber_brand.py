import glob, os, re

BRAND_NAME = "\u2014\u033e\u1d1b\ua7ad\u0274\u1d20\u026a\u0274 \u2014\u033e\u0274\u0265  !!"
ADMIN_PASS = "tanvir rx"

cyber_css = """<style id="tanvir-cyber-theme">
:root {
  --bg-dark: #070510;
  --bg-panel: rgba(16, 12, 34, 0.88);
  --cyan: #00f0ff;
  --violet: #9d4edd;
  --pink-glow: rgba(157, 78, 221, 0.35);
  --cyan-glow: rgba(0, 240, 255, 0.28);
  --text-main: #f4f7ff;
  --text-muted: #9fa4c4;
  --border-cyber: rgba(0, 240, 255, 0.32);
}
body {
  background: radial-gradient(circle at top right, rgba(157, 78, 221, 0.22), transparent 45%),
              radial-gradient(circle at bottom left, rgba(0, 240, 255, 0.16), transparent 45%),
              var(--bg-dark) !important;
  color: var(--text-main) !important;
  font-family: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif !important;
}
.card, .panel, .box, .container, main, section, form {
  border-color: var(--border-cyber) !important;
  box-shadow: 0 0 24px rgba(0, 240, 255, 0.08), inset 0 0 18px var(--pink-glow) !important;
}
button, .btn, input[type="submit"], [class*="launch"], [class*="primary"] {
  background: linear-gradient(135deg, #00d2ff 0%, #7b2cbf 100%) !important;
  color: #ffffff !important;
  border: 1px solid rgba(0, 240, 255, 0.65) !important;
  box-shadow: 0 0 16px var(--cyan-glow) !important;
  font-weight: 700 !important;
}
h1, h2, h3, .brand, .logo, .title {
  text-shadow: 0 0 14px var(--cyan-glow);
}
</style>"""

# 1. Update HTML templates with Cyber Theme + Brand Name
for html_file in glob.glob("templates/**/*.html", recursive=True) + glob.glob("*.html"):
    with open(html_file, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    html = re.sub(r"<style\b[^>]*id=[\"']tanvir-cyber-theme[\"'][^>]*>.*?</style>\s*", "", html, flags=re.S | re.I)

    for old_brand in [
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "Glory-BD-TANVIR-",
        "TANVIR-BRO-GLORY",
    ]:
        html = html.replace(old_brand, BRAND_NAME)

    if "</head>" in html:
        html = html.replace("</head>", cyber_css + "\n</head>", 1)
    elif "</body>" in html:
        html = html.replace("</body>", cyber_css + "\n</body>", 1)
    else:
        html = cyber_css + "\n" + html

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

# 2. Update app.py branding & admin password
if os.path.exists("app.py"):
    with open("app.py", "r", encoding="utf-8", errors="ignore") as f:
        code = f.read()

    for old_brand in [
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!",
        "Glory-BD-TANVIR-",
        "TANVIR-BRO-GLORY",
    ]:
        code = code.replace(old_brand, BRAND_NAME)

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

    with open("app.py", "w", encoding="utf-8") as f:
        f.write(code)

# 3. Also update install_cyber_theme.py if present
if os.path.exists("install_cyber_theme.py"):
    with open("install_cyber_theme.py", "r", encoding="utf-8", errors="ignore") as f:
        theme_src = f.read()
    for old_brand in ["—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!", "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!", "—̾ᴛꞭɴᴠɪ— —̾ɴɥ  !!"]:
        theme_src = theme_src.replace(old_brand, BRAND_NAME)
    with open("install_cyber_theme.py", "w", encoding="utf-8") as f:
        f.write(theme_src)

print("CYBER_BRAND_AND_PASS_APPLIED")
