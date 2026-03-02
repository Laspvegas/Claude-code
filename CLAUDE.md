# 転職エージェント自動化システム

## 概要

Claude Code CLIから呼び出す転職活動サポートエージェント。
Notion・Google Calendar・Indeed・Web検索を連携させて転職活動を自動化する。

## コマンド一覧

### 朝の求人紹介（毎朝挨拶時に実行）

```bash
python job_agent.py morning
```

- Notionの既存求人と重複しない新着求人を20〜30件取得
- Indeed + Web検索でスキルマッチした求人を収集
- 自動でNotionの求人トラッカーDBに追加
- 変更ログをNotionに記録

### 面接日程登録・リスケ

```bash
python job_agent.py interview "株式会社〇〇 2026-03-10 14:00 オンライン Zoom"
```

- Google Calendarに面接イベントを自動作成
- 既存イベントがあれば自動でリスケ処理
- Notionのステータスを「面接調整中」に更新

### 面接リマインド確認

```bash
python job_agent.py remind
```

- 3日以内の面接をカレンダーから検出
- 準備チェックリストと面接対策情報を出力

### Notion全体同期

```bash
python job_agent.py sync
```

- DB全体の整合性チェック
- 期限切れ求人・ステータス不整合を自動修正

## セットアップ

### 必要な環境変数

```bash
export ANTHROPIC_API_KEY="your-api-key"
```

### 依存パッケージ

```bash
pip install anthropic
```

### MCP接続（Claude Codeの設定で済んでいる場合は不要）

- Notion MCP: https://mcp.notion.com/mcp
- Google Calendar MCP: https://gcal.mcp.claude.com/mcp
- Indeed MCP: https://mcp.indeed.com/claude/mcp

## Notionデータ構造

### 求人トラッカー DB

- URL: https://www.notion.so/1ad4fea7d9964925a09b03e32cc2e968
- Collection ID: d923c295-a4f3-4653-ae71-c0b414114c50

| プロパティ | 型 | 説明 |
|---|---|---|
| 求人名 | TITLE | 求人タイトル |
| 会社名 | TEXT | 企業名 |
| 応募状況 | SELECT | 未応募/応募済み/書類選考中/面接調整中/面接済み/内定/不採用 |
| マッチ度 | SELECT | 高/中/低 |
| 求人URL | URL | Indeed等の求人ページURL |
| 雇用形態 | SELECT | 正社員/契約社員/業務委託など |
| 在宅勤務 | SELECT | フルリモート/一部在宅可/出社必須/不明 |
| 給与 | TEXT | 給与情報 |
| 応募期限 | DATE | 締め切り日 |
| メモ・志望動機 | TEXT | 自由記述 |
| 強み活用ポイント | TEXT | アピールポイント |

## ユーザープロフィール（エージェント参照用）

- **名前**: コー
- **在住**: 埼玉
- **稼働**: 週30時間（週3〜5日）
- **メインスキル**: 動画編集・切り抜き動画・VTuber切り抜き・チャンネル運用
- **ツール**: Adobe Premiere Pro, Photoshop, Illustrator, Stable Diffusion, YMM4
- **実績**: 大手VTuberグループ切り抜き/個人Vtuber/5chスレ系動画/チャンネル運用

## 使用上の注意

- 毎朝「おはよう」等の挨拶後、Claude Codeで `python job_agent.py morning` を実行
- 面接が決まったらすぐ `python job_agent.py interview [詳細]` を実行
- Notionへの変更は全て自動でログに記録される

## ファイル構成

```
├── CLAUDE.md          # このファイル（Claude Code設定）
├── job_agent.py       # メインスクリプト
└── README.md          # 使い方ガイド
```
