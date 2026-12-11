"""ぷしゅの公開ページ（日本語だけ）を作る。  uv run --with pillow python3 build.py

ページは「ディレクトリ/index.html」の形（アプリが /terms/ /privacy/ /support/ を開く）。
アイコンは ~/pushu の AppIcon から favicon などを作る。
App Store に並んだら APP_ID を入れて作り直す（トップの MobileApplication とボタンに App Store の URL が入る）。
"""
import json
import os

from PIL import Image

BASE = "https://pushu.process-craft-ai.com/"
APP_ID = ""
NAME = "ぷしゅ"
MAIL = "rintaro.sakino@process-craft-ai.com"
ICON = os.path.expanduser("~/pushu/Pushu/Resources/Assets.xcassets/AppIcon.appiconset/icon-1024.png")
UPDATED = "2026年12月11日"
NAV = [("", "トップ"), ("privacy/", "プライバシーポリシー"), ("terms/", "利用規約"), ("support/", "サポート")]


def store_url():
    return f"https://apps.apple.com/jp/app/id{APP_ID}" if APP_ID else ""


def cta():
    """App Store のボタン（APP_ID が決まるまでは出さない）。"""
    return f'<p><a class="cta" href="{store_url()}">App Store でダウンロード</a></p>\n' if APP_ID else ""


def json_ld():
    site = {"@type": "WebSite", "@id": BASE + "#website", "name": NAME,
            "alternateName": ["Pushu", "ぷしゅ アンガーマネジメント"], "url": BASE, "inLanguage": "ja"}
    app = {"@type": "MobileApplication", "name": NAME, "operatingSystem": "iOS",
           "applicationCategory": "HealthApplication", "url": store_url() or BASE}
    data = {"@context": "https://schema.org", "@graph": [site, app]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def meta(path, title, desc):
    url = BASE + path
    itunes = f'<meta name="apple-itunes-app" content="app-id={APP_ID}">\n' if APP_ID else ""
    return f"""<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}icon-512.png">
{itunes}"""


def head(path, title, desc):
    return f"""<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta(path, title, desc)}<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
{json_ld() if path == "" else ""}
</head>
<body>
<header><a class="brand" href="/"><img src="/icon-192.png" alt="" width="40" height="40">{NAME}</a></header>
<main>
"""


def foot():
    links = "".join(f'<a href="/{path}">{label}</a>' for path, label in NAV)
    return f"""</main>
<footer><nav>{links}</nav>
<p>© 2026 Process Craft AI</p></footer>
</body>
</html>
"""


def write(path, title, desc, body):
    out = os.path.join(path, "index.html") if path else "index.html"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    text = body.format(mail=MAIL, updated=UPDATED, cta=cta())
    with open(out, "w") as f:
        f.write(head(path, title, desc) + text + foot())


def icons():
    im = Image.open(ICON).convert("RGB")
    im.resize((180, 180), Image.LANCZOS).save("apple-touch-icon.png")
    im.resize((192, 192), Image.LANCZOS).save("icon-192.png")
    im.resize((512, 512), Image.LANCZOS).save("icon-512.png")
    im.save("favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


def sitemap():
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.write("".join(f"<url><loc>{BASE}{path}</loc></url>\n" for path, _ in NAV) + "</urlset>\n")
    with open("robots.txt", "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")


if __name__ == "__main__":
    import pages
    icons()
    for path, (title, desc, body) in pages.PAGES.items():
        write(path, title, desc, body)
    sitemap()
    open(".nojekyll", "w").close()
    with open("CNAME", "w") as f:
        f.write("pushu.process-craft-ai.com")
    print("ok")
