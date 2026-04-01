# 🚀 ポートフォリオサイト

Python (Flask) で作ったシンプルなポートフォリオサイトです。

---

## 📁 ファイル構成

```
portfolio/
├── app.py              # Flaskアプリ本体（触らなくてOK）
├── config.py           ★ ← 内容を更新するのはここだけ！
├── requirements.txt    # 必要ライブラリ一覧
├── templates/
│   └── index.html      # HTMLテンプレート
└── static/
    ├── css/style.css   # デザイン
    ├── js/main.js      # アニメーション
    └── images/         # 顔写真はここに入れる（例: avatar.jpg）
```

---

## ▶ ローカルで起動する

```bash
# 1. ライブラリをインストール
pip install -r requirements.txt

# 2. 起動
python app.py

# → http://localhost:5000 をブラウザで開く
```

---

## ✏ 内容を更新する

**`config.py` を編集するだけ** でサイトの内容が変わります。

| 項目 | 変数名 |
|------|--------|
| 名前・肩書き | `name`, `title`, `tagline` |
| 自己紹介文 | `bio` |
| SNS・メール | `links` |
| スキルバー | `skills` |
| プロジェクト | `projects` |
| 経歴タイムライン | `timeline` |
| テーマカラー | `theme.accent_color` |

---

## 🌐 公開する方法（Render.com ＝ 無料・簡単）

### 手順（10分でできます）

**1. GitHubにアップロード**
```bash
git init
git add .
git commit -m "first commit"
# GitHubで新リポジトリ作成後：
git remote add origin https://github.com/あなたのID/portfolio.git
git push -u origin main
```

**2. Render.com でデプロイ**
1. [render.com](https://render.com) にアクセスしてGitHubでログイン
2. 「New +」→「Web Service」をクリック
3. 作ったリポジトリを選択
4. 設定を入力：
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free
5. 「Create Web Service」をクリック
6. 2〜3分後にURLが発行される → そのURLを共有すればOK！

---

## 🎨 デザインを変更したい場合

`static/css/style.css` の先頭にある `:root {}` を編集します：

```css
:root {
  --accent: #6C63FF;   /* ← メインカラーを変更 */
  --bg:     #0A0A0F;   /* ← 背景色を変更 */
}
```

---

## 📸 顔写真を入れる場合

1. 写真を `static/images/avatar.jpg` として保存
2. `config.py` の `avatar_image` を `"images/avatar.jpg"` に変更

---

## 🔄 更新をデプロイする

```bash
git add .
git commit -m "プロジェクト追加"
git push
```

GitHubにpushするだけでRenderが自動的に更新します。
