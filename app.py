# ============================================================
#  app.py — Flaskアプリ本体
#  通常はここを編集する必要はありません
# ============================================================

from flask import Flask, render_template
from config import SITE_CONFIG

app = Flask(__name__)


@app.route("/")
def index():
    """トップページ（全セクションを1ページに表示）"""
    return render_template("index.html", c=SITE_CONFIG)


@app.route("/health")
def health():
    """サーバーが動いているか確認用エンドポイント"""
    return {"status": "ok", "name": SITE_CONFIG["name"]}


if __name__ == "__main__":
    # python app.py で起動した場合はデバッグモードで実行
    app.run(debug=True, host="0.0.0.0", port=5000)
