# 転職エージェント自動化システム

動画編集・コンテンツクリエイター向けの転職活動自動化ツール。
Claude Code × Notion × Google Calendar × Indeed を連携させて転職活動をサポートする。

-----

## クイックスタート

### 1. 環境準備

```bash
# Anthropic APIキーを設定
export ANTHROPIC_API_KEY="sk-ant-..."

# 依存パッケージをインストール
pip install anthropic
```

### 2. Claude Codeで使う

```bash
# このフォルダをClaude Codeで開く
cd job-agent

# 朝の求人チェック（毎朝実行）
python job_agent.py morning

# 面接日程を登録
python job_agent.py interview "株式会社ミライベース 2026-03-10 14:00 オンライン"

# 面接リマインド確認
python job_agent.py remind

# Notion全体を同期
python job_agent.py sync
```

-----

## 機能一覧

### `morning` - 朝の求人紹介

毎朝「おはよう」と挨拶したら実行。
動画編集・SNSクリエイター・VTuber関連の求人を20〜30件自動取得し、Notionに追加する。

**やること:**

- Notionの既存求人と重複チェック
- IndeedとWeb検索で新着求人を取得
- マッチ度を自動判定してNotionに追加
- 変更ログをNotionに記録

-----

### `interview` - 面接日程登録・リスケ

面接が決まったら即実行。カレンダーとNotionを両方更新する。

```bash
# 新規登録
python job_agent.py interview "株式会社〇〇 2026-03-15 15:00 対面 渋谷オフィス"

# リスケ（同じコマンドで上書き）
python job_agent.py interview "株式会社〇〇 2026-03-20 11:00 オンライン Zoom"
```

**やること:**

- Google Calendarにイベント追加（リスケ時は自動更新）
- Notionのステータスを「面接調整中」に更新
- 変更ログをNotionに記録

-----

### `remind` - 面接リマインド

3日以内に面接がある場合に通知。毎朝 morning と一緒に実行推奨。

**やること:**

- カレンダーから3日以内の面接イベントを検出
- 面接対策情報を表示
- 準備チェックリストを出力

-----

### `sync` - Notion全体同期

週1回くらいの頻度で実行。整合性チェックと一括更新。

**やること:**

- 応募期限切れ求人の確認
- カレンダーとNotionのステータス整合性チェック
- 不整合を自動修正
- 転職活動の現状サマリーを出力

-----

## Notion連携先

| ページ | URL |
|---|---|
| 転職活動ハブ | https://www.notion.so/3166d3147cce8057a463e4f47d151f8d |
| 求人トラッカーDB | https://www.notion.so/1ad4fea7d9964925a09b03e32cc2e968 |

-----

## 注意事項

- `ANTHROPIC_API_KEY` の設定を忘れずに
- MCP連携（Notion/GCal/Indeed）はClaude Codeの設定で有効化が必要
- 求人の重複チェックはURL優先、なければ「会社名+求人名」で判定

-----

## トラブルシューティング

**Q: MCPツールが動かない**
A: Claude Codeの設定でNotion・Google Calendar・IndeedのMCPが有効になっているか確認

**Q: 求人が追加されない**
A: Notionのアクセス権限とAPIキーの設定を確認

**Q: カレンダーに追加されない**
A: Google CalendarのMCP認証が完了しているか確認
