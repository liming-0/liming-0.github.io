# り～みんの部屋 / LIMING'S ROOM

個人の知的活動を分野別に公開する静的サイトです。

- 総合トップ: https://liming-0.github.io/
- 英語史研究ポータル: https://liming-0.github.io/hel/
- 大母音推移の研究動向: https://liming-0.github.io/hel/slides/gvs-research-slides/
- GVSG: https://liming-0.github.io/hel/gvsg/ （ブラウザ実行版の準備中）
- note: https://note.com/liming_0/m/m7b6d4672670a

## ローカルで確認
Python 3 がある環境でリポジトリのルートから：

```sh
python tools/check_site.py
python -m http.server 8000
```

ブラウザで http://localhost:8000/ を開きます。静的HTML/CSSのため総合トップと既存スライドにビルドは不要です。スライドは元の自己完結型HTMLを変更せずに配置しています。表紙画像は古文書を題材にした既存のイラストです。

## GitHub Pages

リポジトリの Settings → Pages → Build and deployment で
`Deploy from a branch`、`main`、`/ (root)` を選択します。
`.nojekyll` により静的ファイルを直接配信します。
公開時は `main` に push 後、Actions と公開URLで結果を確認してください。

## コンテンツの追加

- 新しい分野：ルート直下に独立ディレクトリを作り、トップにリンクを追加。
- 研究スライド：`hel/slides/テーマ名/index.html` として配置し、`hel/index.html` にリンク。
- GVSG：別途管理する開発用プロジェクトから、検証済みブラウザ実行版だけ `hel/gvsg/` に配置。NetLogo Web HTML単体なら `index.html` として配置。Vite等のビルド版は base を `/hel/gvsg/`（または相対パス）に合わせる。公開前にデータ、ライセンス、相対リンク、動作を確認し、英語史ポータルの「開発準備中」表示も更新する。

既存 MIT LICENSE はリポジトリのものをそのまま保持します。論文本文や第三者資料の権利は原著者等に帰属します。
Codex には `AGENTS.md` を参照させてください。
