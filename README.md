# pushu-site

アンガーマネジメントアプリ「ぷしゅ」（`~/pushu`）の公開ページ。予定の URL は https://pushu.process-craft-ai.com/ （GitHub Pages・独自ドメイン。DNS は Route 53 の CNAME `pushu` → `taro1025.github.io`）。**まだ公開していない。**

- ページ: `/`・`/privacy/`・`/terms/`・`/support/`（日本語だけ）。アプリの課金の画面と設定が `/terms/` `/privacy/` `/support/` を開くので、パスを変えない。
- 書き直すときは `pages.py`（本文）を直して `uv run --with pillow python3 build.py`。アイコンはアプリの `icon-1024.png` から作る。
- App Store に並んだら `build.py` の `APP_ID` を入れて作り直す（トップに App Store のボタンと `apple-itunes-app` が入る）。
- 値段・体験を変えたら、トップ・利用規約の文も直す（アプリの `Products.storekit` と App Store Connect の設定）。
