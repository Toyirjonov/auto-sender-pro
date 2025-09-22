import os
import configparser

DEFAULT_CONFIG = {
    'SENDING': {
        'loop_enabled': 'true',
        'loop_delay_seconds': '300',
        'min_delay_between_groups': '2',
        'max_delay_between_groups': '5',
        'extra_text': 'none',
        'message_link': 'none',
        'target_group_type': 'all'
    },
    'PROTECTION': {
        'max_cycles_per_day': '5',
        'reset_hour': '0',
        'flood_wait_handling': 'true',
        'max_errors_per_account': '3'
    },
    'LOGGING': {
        'log_enabled': 'true',
        'log_file': 'stats.log',
        'log_mode': 'append',
        'print_console': 'true'
    },
    'ADVANCED': {
        'reply_random_message': 'true',
        'send_as_reply_probability': '0.3'
    }
}


def load_main_config(path='config.ini'):
    config = configparser.ConfigParser()

    if not os.path.exists(path):
        config.read_dict(DEFAULT_CONFIG)
        with open(path, 'w', encoding='utf-8') as f:
            config.write(f)
    else:
        config.read(path, encoding='utf-8')
        for section, options in DEFAULT_CONFIG.items():
            if section not in config:
                config[section] = options
            else:
                for key, val in options.items():
                    if key not in config[section]:
                        config[section][key] = val
        with open(path, 'w', encoding='utf-8') as f:
            config.write(f)
    return config
