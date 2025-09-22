import os
import configparser

ACCOUNTS_FILE = 'accounts.ini'
SESSIONS_DIR = 'sessions'


def load_all_accounts():
    if not os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, 'w', encoding='utf-8') as f:
            f.write("; Пример:\n[account1]\napi_id = 123\napi_hash = yourhash\nsession_name = acc1\n")
        print("файл accounts.ini создан, Заполните екго.")
        return []

    config = configparser.ConfigParser()
    config.read(ACCOUNTS_FILE, encoding='utf-8')

    accounts = []
    for section in config.sections():
        api_id = config[section].get('api_id')
        api_hash = config[section].get('api_hash')
        session_name = config[section].get('session_name')

        if not all([api_id, api_hash, session_name]):
            print(f"пропущены данные в секции [{section}]")
            continue

        accounts.append({
            'api_id': int(api_id),
            'api_hash': api_hash,
            'session_name': session_name,
            'section': section
        })
    return accounts


def get_session_path(name):
    if not os.path.exists(SESSIONS_DIR):
        os.makedirs(SESSIONS_DIR)
    return os.path.join(SESSIONS_DIR, name)