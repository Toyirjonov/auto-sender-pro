import os
import re
from datetime import datetime


def parse_link(link):
    m = re.match(r"https://t\.me/([^/]+)/(\d+)", link)
    if m:
        return m.group(1), int(m.group(2))
    return None, None


async def fetch_message(client, link):
    if not link or link.lower() == "none":
        return None
    chat, msg_id = parse_link(link)
    if not chat or not msg_id:
        return None
    try:
        return await client.get_messages(chat, ids=msg_id)
    except Exception as e:
        print("ошибка при получении сообщения:", e)
        return None


def log_stat(path, account, group, success, sent_message, note=''):

    widths = {
        "time": 20,
        "account": 15,
        "group": 50,
        "success": 9,
        "message": 120,
        "note": 40,
    }

    header = (
        f"{'Время':<{widths['time']}} | "
        f"{'Сессия':<{widths['account']}} | "
        f"{'Группа':<{widths['group']}} | "
        f"{'Успех':<{widths['success']}} | "
        f"{'Сообщение':<{widths['message']}} | "
        f"{'Комментарий':<{widths['note']}}\n"
        + "-" * (sum(widths.values()) + 15) + "\n"
    )

    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(header)

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    row = (
        f"{now:<{widths['time']}} | "
        f"{account:<{widths['account']}} | "
        f"{group:<{widths['group']}} | "
        f"{str(success):<{widths['success']}} | "
        f"{(sent_message or ''):<{widths['message']}} | "
        f"{note:<{widths['note']}}\n"
    )

    with open(path, "a", encoding="utf-8") as f:
        f.write(row)
