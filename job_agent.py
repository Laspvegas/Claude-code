#!/usr/bin/env python3
"""
転職エージェント自動化スクリプト
Claude Code CLI から呼び出して使う

使い方:
python job_agent.py morning       # 朝の挨拶 → 新着求人紹介
python job_agent.py interview     # 面接日程をカレンダーに登録/更新
python job_agent.py remind        # 面接リマインド確認
python job_agent.py sync          # Notion全体を同期・更新チェック
"""

import os
import sys
import json
import datetime
from anthropic import Anthropic

# ============================================================
# 設定 (環境変数で管理)
# ============================================================

NOTION_DB_ID = "collection://d923c295-a4f3-4653-ae71-c0b414114c50"
NOTION_PAGE_ID = "3166d314-7cce-8057-a463-e4f47d151f8d"  # 転職活動棚卸ページ
NOTION_TRACKER_DB_URL = "https://www.notion.so/1ad4fea7d9964925a09b03e32cc2e968"

# MCP サーバー設定
MCP_SERVERS = [
    {"type": "url", "url": "https://mcp.notion.com/mcp",         "name": "notion"},
    {"type": "url", "url": "https://gcal.mcp.claude.com/mcp",    "name": "gcal"},
    {"type": "url", "url": "https://mcp.indeed.com/claude/mcp",  "name": "indeed"},
]

# プロファイル（Notionから取得した棚卸し情報）
USER_PROFILE = """
【ユーザープロフィール】埼玉在住、コーさん
【スキル】動画編集・切り抜き動画・VTuber切り抜き・チャンネル運用・ゆっくり動画・SNS動画
【ツール】Adobe Premiere Pro, Photoshop, Illustrator, Stable Diffusion, YMM4
【実績】大手VTuberグループ切り抜き、個人Vtuber切り抜きショート、5chスレ反応系動画、チャンネル運用BM
【希望】週30時間稼働可能（週3〜5日）
【Notion求人トラッカーDB】{db_url}
""".format(db_url=NOTION_TRACKER_DB_URL)


# ============================================================
# Claude API クライアント
# ============================================================

client = Anthropic()


def run_agent(mode: str, extra_info: str = ""):
    """エージェントを実行してNotionとカレンダーを操作する"""

    today = datetime.date.today().strftime("%Y年%m月%d日")
    now = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    # モードごとのシステムプロンプトとユーザーメッセージ
    if mode == "morning":
        system = f"""あなたは優秀な転職エージェントAIです。
今日は{today}です。

ユーザー情報:
{USER_PROFILE}

【タスク: 朝の求人紹介】
1. まず Notion の求人トラッカー DB ({NOTION_TRACKER_DB_URL}) を取得し、
   既に登録済みの求人URL・会社名・求人名の一覧を把握する（重複除去のため）
2. Indeed MCP で、ユーザーのスキル（動画編集・動画クリエイター・VTuber関連・SNS運用）に
   マッチする新着求人を検索する（キーワード例：動画編集、動画クリエイター、SNS動画、コンテンツ制作）
3. 既存DBに登録済みの求人と重複しないものを厳選して20〜30件抽出
4. 各求人を Notion の求人トラッカー DB に追加する（応募状況=「未応募」、マッチ度を判定して設定）
5. 追加した求人の変更ログを Notion の転職活動ページ ({NOTION_PAGE_ID}) に記録する
6. 最後に追加した求人のサマリーを出力する

重複チェックは求人URLまたは（会社名+求人名）の組み合わせで行うこと。
Notionへの書き込みは必ず実行し、何を変更したか明記すること。"""

        user_msg = f"おはよう！今日{today}の新着求人を調べて、Notionに追加してください。"

    elif mode == "interview":
        system = f"""あなたは優秀な転職エージェントAIです。
今日は{today}、現在時刻は{now}です。

ユーザー情報:
{USER_PROFILE}

【タスク: 面接日程の登録・更新】
1. Notion の求人トラッカー DB を取得し、「面接調整中」「書類選考中」の求人を確認
2. ユーザーが提供した面接情報をもとに:
   - Google カレンダーに面接イベントを作成または更新（既存イベントがあればリスケ）
   - イベントタイトル例: 「【面接】{{会社名}}_{{求人名}}」
   - 説明欄に会社名・求人URL・担当者情報を記載
3. Notion の該当求人ページのステータスを「面接調整中」または「面接済み」に更新
4. 変更内容をNotionの転職活動ページに記録する

ユーザーから面接情報（会社名・日時・場所・形式）を受け取ること。"""

        user_msg = extra_info if extra_info else "面接の日程を教えてください（会社名・日時・場所・オンライン/対面）"

    elif mode == "remind":
        system = f"""あなたは優秀な転職エージェントAIです。
今日は{today}、現在時刻は{now}です。

【タスク: 面接リマインド】
1. Google カレンダーから今日から3日以内の「面接」関連イベントを取得
2. Notion の求人トラッカー DB から対応する求人情報を取得
3. 面接が近い場合はリマインドメッセージを出力:
   - 面接日時・会社名・形式（オンライン/対面）
   - 面接対策ページ（Notionにあれば）のリンク
   - 準備チェックリスト（自己紹介・志望動機・逆質問など）
4. Notionの更新が必要な場合は更新し、変更内容を明記する"""

        user_msg = f"今日{today}の面接リマインドをチェックしてください。"

    elif mode == "sync":
        system = f"""あなたは優秀な転職エージェントAIです。
今日は{today}です。

【タスク: Notion全体の同期・更新チェック】
1. Notion の求人トラッカー DB 全体を確認
2. 以下をチェックして必要なら更新:
   - 応募期限が過ぎている求人のステータスを確認
   - カレンダーの面接イベントとNotionのステータスの整合性確認
   - 面接済みなのにステータスが更新されていない求人
3. 全ての変更を実行し、変更ログをNotionに記録する
4. 転職活動の現状サマリーを出力する"""

        user_msg = "転職活動のNotionを全体同期・更新チェックしてください。"

    else:
        print(f"不明なモード: {mode}")
        print("使い方: python job_agent.py [morning|interview|remind|sync]")
        sys.exit(1)

    # エージェント実行
    print(f"\n転職エージェント起動中… モード: {mode}")
    print("=" * 60)

    messages = [{"role": "user", "content": user_msg}]

    # agentic loop
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=8192,
            system=system,
            messages=messages,
            mcp_servers=MCP_SERVERS,
            tools=[
                {
                    "type": "web_search_20250305",
                    "name": "web_search",
                }
            ],
        )

        # アシスタントのメッセージを履歴に追加
        messages.append({"role": "assistant", "content": response.content})

        # レスポンスを処理
        tool_use_found = False
        for block in response.content:
            if block.type == "text":
                print(block.text)
            elif block.type in ("tool_use", "mcp_tool_use"):
                tool_use_found = True
                tool_name = getattr(block, "name", "unknown")
                print(f"\nツール実行中: {tool_name}")

        # stop_reason が "end_turn" か tool_use がなければ終了
        if response.stop_reason == "end_turn" or not tool_use_found:
            break

        # stop_reason が tool_use なら次のターンへ（MCP結果は自動処理）
        if response.stop_reason != "tool_use":
            break

    print("\n" + "=" * 60)
    print("転職エージェント処理完了")


# ============================================================
# エントリーポイント
# ============================================================

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    mode = sys.argv[1]
    extra = " ".join(sys.argv[2:]) if len(sys.argv) > 2 else ""

    run_agent(mode, extra)
