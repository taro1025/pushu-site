# pushu-site

アンガーマネジメントアプリ「ぷしゅ」（`~/pushu`）の公開ページ。https://pushu.process-craft-ai.com/ （GitHub Pages・独自ドメイン・HTTPS 強制。リポジトリは `taro1025/pushu-site`、DNS は Route 53 の CNAME `pushu` → `taro1025.github.io`）。2026-12-11 に公開し、Search Console に登録して sitemap を送った（`~/aio-writer/ops/search_console.py`）。

- ページ: `/`・`/privacy/`・`/terms/`・`/support/`（日本語だけ）。アプリの課金の画面と設定が `/terms/` `/privacy/` `/support/` を開くので、パスを変えない。
- 書き直すときは `pages.py`（本文）を直して `uv run --with pillow python3 build.py`。アイコンはアプリの `icon-1024.png` から作る。
- App Store に並んだら `build.py` の `APP_ID` を入れて作り直す（トップに App Store のボタンと `apple-itunes-app` が入る）。
- 値段・体験を変えたら、トップ・利用規約の文も直す（アプリの `Products.storekit` と App Store Connect の設定）。
