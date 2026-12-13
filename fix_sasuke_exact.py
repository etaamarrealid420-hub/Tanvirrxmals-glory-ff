import glob, os, re

BRAND = "\u2014\u033e\u1d1b\ua7ad\u0274\u1d20\u026a\u0274 \u2014\u033e\u0274\u0265  !!"

sasuke_css = """<style id="tanvir-sasuke-exact">
:root {
  --bg-void: #040208;
  --bg-card: rgba(12, 8, 25, 0.88);
  --purple-glow: rgba(157, 78, 221, 0.35);
  --crimson-glow: rgba(255, 30, 66, 0.24);
  --chidori-glow: rgba(56, 189, 248, 0.24);
}

html, body {
  min-height: 100vh;
  margin: 0;
  background:
    radial-gradient(circle at 80% 18%, var(--crimson-glow), transparent 35%),
    radial-gradient(circle at 20% 82%, var(--chidori-glow), transparent 42%),
    radial-gradient(circle at 50% 42%, var(--purple-glow), transparent 58%),
    linear-gradient(160deg, #040208 0%, #0b0618 55%, #05030b 100%) !important;
  color: #f8f7ff !important;
}

.card, .login-box, .auth-card, .panel, form {
  background: var(--bg-card) !important;
  backdrop-filter: blur(12px);
  border: 1px solid rgba(157, 78, 221, 0.45) !important;
  border-radius: 16px !important;
  box-shadow:
    0 12px 36px rgba(0, 0, 0, 0.7),
    0 0 24px var(--purple-glow),
    inset 0 0 16px rgba(56, 189, 248, 0.08) !important;
}

h1, h2, h3, .brand, .logo, .title, .card-title, .login-title, .tanvir-brand-exact {
  text-transform: none !important;
  color: #ffffff !important;
  letter-spacing: 0.4px;
  text-shadow:
    0 0 12px rgba(157, 78, 221, 0.65),
    0 0 24px rgba(255, 30, 66, 0.30) !important;
}
</style>"""

sasuke_js = f"""<script id="tanvir-sasuke-exact-js">
document.addEventListener("DOMContentLoaded", function () {{
  const BRAND = {BRAND!r};
  try {{ document.title = BRAND; }} catch (e) {{}}

  document.querySelectorAll(".sasuke-sigil-bar").forEach((el) => el.remove());

  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const patterns = [
    /—͞ᴛꫝɴᴠɪʀ\s*—͞ʀx\s*!!/g,
    /—͞ᴛꫝɴᴠɪʀ\s*—͞ʀx/g,
    /TANVIR\s*RX/gi,
    /TANVIRXGLORY/gi,
    /JXE\s*BR\s*RANK\s*GLORY/gi,
  ];

  let node;
  while ((node = walker.nextNode())) {{
    const raw = node.nodeValue || "";
    if (!raw.trim()) continue;
    let updated = raw;
    for (const rx of patterns) {{
      updated = updated.replace(rx, BRAND);
    }}
    if (updated !== raw) {{
      node.nodeValue = updated;
      if (node.parentElement) {{
        node.parentElement.classList.add("tanvir-brand-exact");
        node.parentElement.style.setProperty("text-transform", "none", "important");
      }}
    }}
  }}
}});
</script>"""

for html_file in glob.glob("templates/**/*.html", recursive=True) + glob.glob("*.html"):
    with open(html_file, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    html = re.sub(r"<style\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</style>\s*", "", html, flags=re.S | re.I)
    html = re.sub(r"<script\b[^>]*id=[\"']tanvir-[^\"']*[\"'][^>]*>.*?</script>\s*", "", html, flags=re.S | re.I)
    html = re.sub(r"<div\b[^>]*class=[\"'][^\"']*sasuke-sigil-bar[^\"']*[\"'][^>]*>.*?</div>\s*", "", html, flags=re.S | re.I)

    for old_b in ["JXE BR RANK GLORY", "TANVIR RX", "TANVIRXGLORY"]:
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

print("SASUKE_EXACT_APPLIED")
