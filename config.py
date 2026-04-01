# ============================================================
#  config.py — サイトのすべての情報を編集するファイル
#  ここを書き換えるだけでサイトの内容が変わります
# ============================================================

SITE_CONFIG = {
    # ---------- 基本情報 ----------
    "name": "Your Name",           # あなたの名前
    "title": "Developer & Designer",  # 肩書き・キャッチコピー
    "tagline": "好きなことを、形にする。",  # サブタイトル
    "bio": (
        "テクノロジーとデザインの交差点で活動しています。"
        "ものづくりを通じて、世界をちょっとだけ面白くしたい。"
    ),
    "avatar_initials": "YN",      # アバターに表示するイニシャル（画像がない場合）
    "avatar_image": "",           # 顔写真のパス（例: "images/avatar.jpg"）空欄なら頭文字を表示

    # ---------- SNS・連絡先 ----------
    "links": {
        "github":   "https://github.com/yourname",
        "twitter":  "https://twitter.com/yourname",
        "linkedin": "https://linkedin.com/in/yourname",
        "email":    "your@email.com",
        "website":  "",   # 他のサイトがあれば
    },

    # ---------- スキル ----------
    "skills": [
        {"name": "Python",      "level": 90},
        {"name": "Web開発",     "level": 75},
        {"name": "データ分析",  "level": 70},
        {"name": "UI/UX",       "level": 60},
        {"name": "機械学習",    "level": 55},
    ],

    # ---------- プロジェクト（取り組み内容） ----------
    "projects": [
        {
            "title": "プロジェクト名 A",
            "description": "どんなものを作ったか、何を解決したかを2〜3文で書く。技術スタックや成果も書くと良い。",
            "tags": ["Python", "Flask", "PostgreSQL"],
            "url": "https://github.com/yourname/project-a",
            "status": "完成",   # "完成" / "開発中" / "アイデア"
        },
        {
            "title": "プロジェクト名 B",
            "description": "このプロジェクトの概要をここに記述。どんな技術を使い、何を学んだかも触れると良い。",
            "tags": ["React", "Node.js", "API"],
            "url": "",
            "status": "開発中",
        },
        {
            "title": "プロジェクト名 C",
            "description": "3つ目のプロジェクト説明。短くても具体的に書くとインパクトが出る。",
            "tags": ["機械学習", "Python", "scikit-learn"],
            "url": "https://github.com/yourname/project-c",
            "status": "完成",
        },
    ],

    # ---------- 経歴・タイムライン ----------
    "timeline": [
        {
            "year": "2024",
            "event": "○○大学 情報工学科 卒業",
            "detail": "卒業論文：〇〇に関する研究",
        },
        {
            "year": "2023",
            "event": "ハッカソン参加・最優秀賞受賞",
            "detail": "チーム4名で48時間開発に挑戦。",
        },
        {
            "year": "2022",
            "event": "プログラミング学習を本格開始",
            "detail": "PythonとWebの基礎を独学でスタート。",
        },
    ],

    # ---------- デザイン設定 ----------
    "theme": {
        "accent_color": "#6C63FF",   # メインカラー（紫系）好きな色に変更可
        "bg_color":     "#0A0A0F",   # 背景色
        "font_google":  "Space+Grotesk:wght@300;400;500;700|Noto+Sans+JP:wght@300;400;700",
    },
}
