import asyncio
import random
from telethon import TelegramClient
from telethon.errors import FloodWaitError

from core.account_manager import get_session_path
from core.utils import fetch_message, log_stat


async def start_auto_sender(config, accounts):
    loop_enabled = config.getboolean('SENDING', 'loop_enabled')
    loop_delay = int(config['SENDING']['loop_delay_seconds'])
    extra_text = config['SENDING']['extra_text']
    message_link = config['SENDING']['message_link']
    stat_file = config['LOGGING']['log_file']
    reply_random = config.getboolean('ADVANCED', 'reply_random_message')
    reply_prob = float(config['ADVANCED']['send_as_reply_probability'])

    for account in accounts:
        print(f"\nЗапуск аккаунта: {account['section']} ({account['session_name']})")
        session_path = get_session_path(account['session_name'])
        client = TelegramClient(session_path, account['api_id'], account['api_hash'])

        await client.start()
        msg = await fetch_message(client, message_link)
        error_count = 0

        while True:
            async for dialog in client.iter_dialogs():
                if not dialog.is_group:
                    continue
                try:
                    reply_id = None
                    if reply_random and random.random() < reply_prob:
                        msgs = await client.get_messages(dialog.id, limit=10)
                        if msgs:
                            reply_id = random.choice(msgs).id

                    sent_text = ""
                    if msg:
                        await client.forward_messages(dialog.id, msg, reply_to=reply_id)
                        sent_text = getattr(msg, "text", "") or "[FORWARDED]"

                    if extra_text.lower() != 'none':
                        m = await client.send_message(dialog.id, extra_text, reply_to=reply_id)
                        sent_text = m.text

                    log_stat(stat_file, account['session_name'], dialog.name, True, sent_text)
                    print(f"отправлено в: {dialog.name}")

                except FloodWaitError as e:
                    wait_time = e.seconds + random.randint(3, 8)
                    print(f"кд в чате {dialog.name}, ждём {wait_time}sek")
                    await asyncio.sleep(wait_time)
                    error_count += 1
                except Exception as e:
                    print(f"ошибка при отправке в {dialog.name}: {e}")
                    error_count += 1
                    log_stat(stat_file, account['session_name'], dialog.name, False, "", str(e))

                delay = random.uniform(
                    float(config['SENDING']['min_delay_between_groups']),
                    float(config['SENDING']['max_delay_between_groups'])
                )
                await asyncio.sleep(delay)

            if not loop_enabled:
                break
            print(f"я закончил короче, ждем {loop_delay} секунд перед повтором...")
            await asyncio.sleep(loop_delay)

        await client.disconnect()