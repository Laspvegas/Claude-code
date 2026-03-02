# 転職エージェント自動化システム

Claude Code CLI から呼び出す転職活動サポートエージェント。
Notion・Google Calendar・Indeed・Web検索を連携して転職活動を自動化します。

## クイックスタート

```bash
# 依存パッケージのインストール
pip install anthropic

# APIキーの設定
export ANTHROPIC_API_KEY="your-api-key"
```

## 使い方

```bash
# 朝の新着求人紹介 → Notionに自動追加
python job_agent.py morning

# 面接日程をカレンダーに登録
python job_agent.py interview "株式会社〇〇 2026-03-10 14:00 オンライン Zoom"

# 面接リマインド確認（3日以内の面接を検出）
python job_agent.py remind

# Notion全体の同期・整合性チェック
python job_agent.py sync
```

## 必要なMCP接続

| サービス | MCP URL |
|---|---|
| Notion | `https://mcp.notion.com/mcp` |
| Google Calendar | `https://gcal.mcp.claude.com/mcp` |
| Indeed | `https://mcp.indeed.com/claude/mcp` |

詳細は [CLAUDE.md](CLAUDE.md) を参照してください。
