import asyncio

from jira_api import get_my_issues
from formatter import format_message
from telegram_api import send_message

issues = get_my_issues()["issues"]

message = format_message(issues)

asyncio.run(send_message(message))