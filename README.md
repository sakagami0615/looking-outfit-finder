# Looking Outfit Finder

衣服画像を解析して、似たようなアイテムを検索・提案するStreamlitアプリケーションです。

## 機能

- 衣服画像のアップロード（PNG, JPEG, GIF, WebP対応）
- AI による画像解析と衣服の特徴抽出
- 楽天市場での類似商品検索
- チャット形式のインタラクティブUI

## アーキテクチャ

本アプリケーションは LangGraph を使用したマルチエージェント システムで構成されています：

1. **Judge Image Node**: アップロード画像が衣服かどうかを判定
2. **Extract Costume Node**: 衣服の特徴（色、種類、スタイルなど）を抽出
3. **Search Costume Node**: 楽天APIを使用して類似商品を検索

## 必要要件

- Python 3.12以上
- OpenAI API キー
- 楽天 API キー（商品検索用）

## セットアップ

1. リポジトリをクローン：
```bash
git clone <repository-url>
cd looking-outfit-finder
```

2. Poetry を使用して依存関係をインストール：
```bash
poetry install
```

3. 環境変数を設定（`.env`ファイルを作成）：
```
OPENAI_API_KEY=your_openai_api_key
RAKUTEN_API_KEY=your_rakuten_api_key
```

4. アプリケーションを起動：
```bash
poetry run streamlit run app.py
```

## 使い方

1. ブラウザで `http://localhost:8501` にアクセス
2. 衣服の画像をアップロード
3. AIが画像を解析し、類似商品を提案します

## 開発

### コードフォーマット

```bash
poetry run ruff format
poetry run ruff check
```

### プロジェクト構造

```
src/
├── agent/          # LangGraph エージェント
├── ec/            # EC サイト連携
└── ui/            # UI コンポーネント
```

## ライセンス

MIT License
