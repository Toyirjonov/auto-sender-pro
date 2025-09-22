import asyncio
from core.config_handler import load_main_config
from core.account_manager import load_all_accounts
from core.sender import start_auto_sender


def main():
    config = load_main_config()
    accounts = load_all_accounts()

    if not accounts:
        print("нет ни одного аккаунта в accounts.ini. добавь по инструкции минимум один аккаунт.")
        return

    asyncio.run(start_auto_sender(config, accounts))


if __name__ == "__main__":
    main()