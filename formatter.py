def format_message(issues):

    if not issues:
        return "🎉 目前沒有符合條件的 Jira 工單！"

    message = ""

    for issue in issues:
        fields = issue["fields"]

        key = issue["key"]
        summary = fields["summary"]
        status = fields["status"]["name"]
        priority = fields["priority"]["name"]

        message += (
            f"📌 {key}\n"
            f"📝 標題：{summary}\n"
            f"🚦 狀態：{status}\n"
            f"🔥 優先級：{priority}\n"
            "────────────────\n"
        )

    return message
