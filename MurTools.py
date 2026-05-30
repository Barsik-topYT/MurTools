import sys
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

import time
import ctypes
import winreg
import subprocess
import shutil
import zipfile
import requests
import tempfile
from datetime import datetime
from pathlib import Path
import platform
import i18n
from colorama import init, Fore, Back, Style

# Инициализация colorama
init(autoreset=True)

# Глобальные настройки
SU_URL = "https://simpleunlocker.ds1nc.ru/release/simpleunlocker_release-u.zip"
SU_INSTALL_PATH = r"C:\Program Files\SU"
SU_EXE_PATH = r"C:\Program Files\SU\simpleunlocker_release\SU.exe"

# Языковые настройки
LANGUAGES = {
    'ru': {
        'title': "MURTOOLS - УНИВЕРСАЛЬНЫЙ НАБОР ИНСТРУМЕНТОВ",
        'by': "by BarsikYT",
        'version': "Версия 3.0",
        'menu_title': "ГЛАВНОЕ МЕНЮ",
        'menu_items': [
            "1. MurBlocker (Блокировщик программ)",
            "2. WinActivator (Активатор Windows)", 
            "3. Simple Unlocker (Разблокировщик)",
            "4. Запустить Simple Unlocker",
            "5. О программе",
            "6. Сменить язык",
            "0. Выход"
        ],
        'admin_required': "Требуются права администратора",
        'admin_check': "Проверка прав администратора...",
        'su_installing': "Установка Simple Unlocker...",
        'su_downloading': "Скачивание Simple Unlocker...",
        'su_extracting': "Распаковка Simple Unlocker...",
        'su_success': "Simple Unlocker успешно установлен!",
        'su_exists': "Simple Unlocker уже установлен",
        'su_not_found': "Simple Unlocker не найден",
        'su_removed': "Simple Unlocker удален",
        'su_running': "Запуск Simple Unlocker...",
        'su_path': "Путь:",
        'press_enter': "Нажмите Enter для продолжения...",
        'invalid_choice': "Неверный выбор",
        'exiting': "Выход...",
        'separator': "=" * 60,
        'about_title': "О ПРОГРАММЕ",
        'gui': {
            'window_title': 'MurTools 3.0',
            'subtitle': 'Универсальный набор инструментов',
            'admin_ok': 'Администратор',
            'no_admin': 'Нет прав администратора',
            'card_murblocker': 'MurBlocker',
            'card_murblocker_desc': 'Блокировка программ и сайтов',
            'card_winactivator': 'WinActivator',
            'card_winactivator_desc': 'Активация Windows 10/11',
            'card_su_info': 'Simple Unlocker',
            'card_su_info_desc': 'Информация о разблокировщике',
            'card_su_run': 'Запустить Simple Unlocker',
            'card_su_run_desc': 'Открыть установленное приложение',
            'card_about': 'О программе',
            'card_about_desc': 'Сведения и управление SU',
            'language': 'Язык',
            'exit': 'Выход',
            'open': 'Открыть',
            'about_window': 'О MurTools',
            'su_manage': 'Simple Unlocker',
            'su_install': 'Установить',
            'su_check': 'Проверить',
            'su_remove': 'Удалить',
            'wa_window': 'WinActivator 2.2',
            'wa_auto': 'Активировать автоматически',
            'wa_manual': 'Активировать выбранную версию',
            'wa_check': 'Проверить статус',
            'wa_log': 'Журнал',
            'wa_system': 'Система',
            'confirm': 'Подтверждение',
            'wa_confirm': 'Начать активацию Windows?',
            'done': 'Готово',
            'error': 'Ошибка',
            'su_not_installed': 'Сначала установите Simple Unlocker в разделе «О программе».',
            'tab_murblocker': 'MurBlocker',
            'tab_winactivator': 'WinActivator',
            'tab_su': 'Simple Unlocker',
            'tab_about': 'О программе',
            'lang_changed': 'Язык интерфейса обновлён.',
            'su_bullets': (
                "• Удаление вирусов и вредоносного ПО\n"
                "• Разблокировка занятых файлов\n"
                "• Очистка системы от блокирующих процессов\n"
                "• Управление запущенными процессами"
            ),
        },
        'about_text': """
╔══════════════════════════════════════════════════════════════╗
║                    MURTOOLS - О ПРОГРАММЕ                    ║
╚══════════════════════════════════════════════════════════════╝

MurTools - универсальный набор инструментов для Windows,
включающий в себя три мощные утилиты:

╔══════════════════════════════════════════════════════════════╗
║                      W I N A C T I V A T O R                 ║
╚══════════════════════════════════════════════════════════════╝
• Легкая и быстрая активация Windows 10/11
• Автоматическое определение версии Windows
• Поддержка всех редакций (Home, Pro, Enterprise, Education)
• Безопасная активация через KMS сервер

╔══════════════════════════════════════════════════════════════╗
║                       M U R B L O C K E R                    ║
╚══════════════════════════════════════════════════════════════╝
• Блокировка запуска нежелательных программ
• Запрет доступа к сайтам через файл hosts
• Гибкая настройка блокировок
• Просмотр и управление текущими блокировками

╔══════════════════════════════════════════════════════════════╗
║                    S I M P L E   U N L O C K E R             ║
╚══════════════════════════════════════════════════════════════╝
• Удаление вирусов и вредоносного ПО
• Разблокировка занятых файлов
• Очистка системы от блокирующих процессов
• Управление запущенными процессами

╔══════════════════════════════════════════════════════════════╗
║                          И Н Ф О Р М А Ц И Я                 ║
╚══════════════════════════════════════════════════════════════╝
• Автор: BarsikYT
• Версия: 3.0
• Дата сборки: 2024
• Требуется: Windows 7/8/8.1/10/11
• Права: Администратора

▸ Все инструменты безопасны и проверены
▸ Рекомендуется использовать для личных нужд
▸ Создано для упрощения системного администрирования"""
    },
    'en': {
        'title': "MURTOOLS - UNIVERSAL TOOLSET",
        'by': "by BarsikYT",
        'version': "Version 3.0",
        'menu_title': "MAIN MENU",
        'menu_items': [
            "1. MurBlocker (Program Blocker)",
            "2. WinActivator (Windows Activator)",
            "3. Simple Unlocker (Unlocker)",
            "4. Run Simple Unlocker",
            "5. About",
            "6. Change Language",
            "0. Exit"
        ],
        'admin_required': "Administrator rights required",
        'admin_check': "Checking administrator rights...",
        'su_installing': "Installing Simple Unlocker...",
        'su_downloading': "Downloading Simple Unlocker...",
        'su_extracting': "Extracting Simple Unlocker...",
        'su_success': "Simple Unlocker installed successfully!",
        'su_exists': "Simple Unlocker already installed",
        'su_not_found': "Simple Unlocker not found",
        'su_removed': "Simple Unlocker removed",
        'su_running': "Running Simple Unlocker...",
        'su_path': "Path:",
        'press_enter': "Press Enter to continue...",
        'invalid_choice': "Invalid choice",
        'exiting': "Exiting...",
        'separator': "=" * 60,
        'about_title': "ABOUT PROGRAM",
        'gui': {
            'window_title': 'MurTools 3.0',
            'subtitle': 'Universal Windows toolkit',
            'admin_ok': 'Administrator',
            'no_admin': 'No administrator rights',
            'card_murblocker': 'MurBlocker',
            'card_murblocker_desc': 'Block programs and websites',
            'card_winactivator': 'WinActivator',
            'card_winactivator_desc': 'Activate Windows 10/11',
            'card_su_info': 'Simple Unlocker',
            'card_su_info_desc': 'Unlocker information',
            'card_su_run': 'Run Simple Unlocker',
            'card_su_run_desc': 'Launch installed app',
            'card_about': 'About',
            'card_about_desc': 'Info and SU management',
            'language': 'Language',
            'exit': 'Exit',
            'open': 'Open',
            'about_window': 'About MurTools',
            'su_manage': 'Simple Unlocker',
            'su_install': 'Install',
            'su_check': 'Check',
            'su_remove': 'Remove',
            'wa_window': 'WinActivator 2.2',
            'wa_auto': 'Activate automatically',
            'wa_manual': 'Activate selected edition',
            'wa_check': 'Check status',
            'wa_log': 'Log',
            'wa_system': 'System',
            'confirm': 'Confirm',
            'wa_confirm': 'Start Windows activation?',
            'done': 'Done',
            'error': 'Error',
            'su_not_installed': 'Install Simple Unlocker from About first.',
            'tab_murblocker': 'MurBlocker',
            'tab_winactivator': 'WinActivator',
            'tab_su': 'Simple Unlocker',
            'tab_about': 'About',
            'lang_changed': 'Interface language updated.',
            'su_bullets': (
                "• Remove viruses and malware\n"
                "• Unlock busy files\n"
                "• Clean blocking processes\n"
                "• Manage running processes"
            ),
        },
        'about_text': """
╔══════════════════════════════════════════════════════════════╗
║                    MURTOOLS - ABOUT PROGRAM                  ║
╚══════════════════════════════════════════════════════════════╝

MurTools - universal toolkit for Windows,
including three powerful utilities:

╔══════════════════════════════════════════════════════════════╗
║                      W I N A C T I V A T O R                 ║
╚══════════════════════════════════════════════════════════════╝
• Easy and fast Windows 10/11 activation
• Automatic Windows version detection
• Support for all editions (Home, Pro, Enterprise, Education)
• Safe activation via KMS server

╔══════════════════════════════════════════════════════════════╗
║                       M U R B L O C K E R                    ║
╚══════════════════════════════════════════════════════════════╝
• Blocking unwanted programs from running
• Restricting website access via hosts file
• Flexible blocking settings
• View and manage current blocks

╔══════════════════════════════════════════════════════════════╗
║                    S I M P L E   U N L O C K E R             ║
╚══════════════════════════════════════════════════════════════╝
• Removing viruses and malware
• Unlocking busy files
• Cleaning system from blocking processes
• Managing running processes

╔══════════════════════════════════════════════════════════════╗
║                         I N F O R M A T I O N                ║
╚══════════════════════════════════════════════════════════════╝
• Author: BarsikYT
• Version: 3.0
• Build date: 2024
• Requirements: Windows 7/8/8.1/10/11
• Rights: Administrator required

▸ All tools are safe and tested
▸ Recommended for personal use
▸ Created to simplify system administration"""
    }
}

def t(key):
    """Функция перевода"""
    return LANGUAGES[i18n.get_language()].get(key, key)

def t_gui(key):
    """Перевод строк GUI"""
    gui = LANGUAGES[i18n.get_language()].get('gui', {})
    if key in gui:
        return gui[key]
    return LANGUAGES['en'].get('gui', {}).get(key, key)

def _is_gui_mode():
    return '--cli' not in sys.argv and '-c' not in sys.argv

def is_admin():
    """Проверяет права администратора"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin(gui=None):
    """Запускает программу с правами администратора"""
    if is_admin():
        return

    if gui is None:
        gui = _is_gui_mode()

    from gui_utils import run_as_admin_elevate, show_admin_message

    if gui:
        show_admin_message(
            t_gui('window_title'),
            t('admin_required') + "\n\nПодтвердите запрос UAC.",
        )
        run_as_admin_elevate(gui=True)
    else:
        print(f"\n{Fore.YELLOW}{t('admin_required')}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{t('admin_check')}{Style.RESET_ALL}")
        time.sleep(2)
        try:
            run_as_admin_elevate(gui=False)
        except Exception as e:
            print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
            input(t('press_enter'))
            sys.exit(1)

def print_header():
    """Выводит заголовок программы"""
    os.system('cls' if os.name == 'nt' else 'clear')
    
    header = f"""
    {Fore.CYAN}{'═' * 60}{Style.RESET_ALL}
    {Fore.WHITE}{Style.BRIGHT}
     ███╗   ███╗██╗   ██╗██████╗ ████████╗ ██████╗  ██████╗ ██╗     ███████╗
     ████╗ ████║██║   ██║██╔══██╗╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
     ██╔████╔██║██║   ██║██████╔╝   ██║   ██║   ██║██║   ██║██║     ███████╗
     ██║╚██╔╝██║██║   ██║██╔══██╗   ██║   ██║   ██║██║   ██║██║     ╚════██║
     ██║ ╚═╝ ██║╚██████╔╝██║  ██║   ██║   ╚██████╔╝╚██████╔╝███████╗███████║
     ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
    {Style.RESET_ALL}
    {Fore.YELLOW}{Style.BRIGHT}{t('title').center(60)}{Style.RESET_ALL}
    {Fore.CYAN}{'═' * 60}{Style.RESET_ALL}
    """
    print(header)

def print_menu():
    """Выводит главное меню"""
    print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}{t('menu_title').center(60)}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}\n")
    
    for item in t('menu_items'):
        print(f"{Fore.WHITE}{item}{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")

# === ФУНКЦИИ ДЛЯ SIMPLE UNLOCKER ===

def download_simple_unlocker():
    """Скачивает Simple Unlocker"""
    print(f"\n{Fore.CYAN}{t('su_downloading')}{Style.RESET_ALL}")
    
    try:
        response = requests.get(SU_URL, stream=True, timeout=30)
        response.raise_for_status()
        
        # Создаем временный файл
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.zip')
        
        # Скачиваем с прогрессом
        total_size = int(response.headers.get('content-length', 0))
        downloaded = 0
        
        with open(temp_file.name, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
                    downloaded += len(chunk)
                    if total_size > 0:
                        percent = (downloaded / total_size) * 100
                        print(f"{Fore.YELLOW}Прогресс: {percent:.1f}%{Style.RESET_ALL}", end='\r')
        
        print(f"\n{Fore.GREEN}✓ Загрузка завершена!{Style.RESET_ALL}")
        return temp_file.name
        
    except Exception as e:
        print(f"{Fore.RED}✗ Ошибка загрузки: {e}{Style.RESET_ALL}")
        return None

def extract_simple_unlocker(zip_path):
    """Распаковывает Simple Unlocker"""
    print(f"\n{Fore.CYAN}{t('su_extracting')}{Style.RESET_ALL}")
    
    try:
        # Создаем папку установки
        os.makedirs(SU_INSTALL_PATH, exist_ok=True)
        
        # Распаковываем архив
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(SU_INSTALL_PATH)
        
        # Удаляем временный файл
        os.unlink(zip_path)
        
        print(f"{Fore.GREEN}✓ Распаковка завершена!{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{t('su_path')} {SU_EXE_PATH}{Style.RESET_ALL}")
        return True
        
    except Exception as e:
        print(f"{Fore.RED}✗ Ошибка распаковки: {e}{Style.RESET_ALL}")
        return False

def install_simple_unlocker():
    """Устанавливает Simple Unlocker"""
    print(f"\n{Fore.CYAN}{t('su_installing')}{Style.RESET_ALL}")
    
    # Проверяем, не установлен ли уже
    if os.path.exists(SU_EXE_PATH):
        print(f"{Fore.YELLOW}⚠ {t('su_exists')}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}{t('su_path')} {SU_EXE_PATH}{Style.RESET_ALL}")
        return True
    
    # Скачиваем
    zip_file = download_simple_unlocker()
    if not zip_file:
        return False
    
    # Распаковываем
    if extract_simple_unlocker(zip_file):
        print(f"\n{Fore.GREEN}✓ {t('su_success')}{Style.RESET_ALL}")
        return True
    else:
        return False

def run_simple_unlocker():
    """Запускает Simple Unlocker"""
    print(f"\n{Fore.CYAN}{t('su_running')}{Style.RESET_ALL}")
    
    if not os.path.exists(SU_EXE_PATH):
        print(f"{Fore.RED}✗ {t('su_not_found')}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Сначала установите через меню в пункте 'О программе'{Style.RESET_ALL}")
        return False
    
    try:
        subprocess.Popen([SU_EXE_PATH], shell=True)
        print(f"{Fore.GREEN}✓ Simple Unlocker запущен!{Style.RESET_ALL}")
        return True
    except Exception as e:
        print(f"{Fore.RED}✗ Ошибка запуска: {e}{Style.RESET_ALL}")
        return False

def check_simple_unlocker():
    """Проверяет установку Simple Unlocker"""
    print(f"\n{Fore.CYAN}Проверка установки Simple Unlocker...{Style.RESET_ALL}")
    
    if os.path.exists(SU_EXE_PATH):
        print(f"{Fore.GREEN}✓ Simple Unlocker установлен{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Путь: {SU_EXE_PATH}{Style.RESET_ALL}")
        
        # Проверяем размер файла
        file_size = os.path.getsize(SU_EXE_PATH) / (1024 * 1024)  # В МБ
        print(f"{Fore.WHITE}Размер: {file_size:.2f} МБ{Style.RESET_ALL}")
        
        # Проверяем дату создания
        create_time = os.path.getctime(SU_EXE_PATH)
        create_date = datetime.fromtimestamp(create_time).strftime('%Y-%m-%d %H:%M:%S')
        print(f"{Fore.WHITE}Установлен: {create_date}{Style.RESET_ALL}")
        
        return True
    else:
        print(f"{Fore.RED}✗ Simple Unlocker НЕ установлен{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Ожидаемый путь: {SU_EXE_PATH}{Style.RESET_ALL}")
        return False

def remove_simple_unlocker():
    """Удаляет Simple Unlocker"""
    print(f"\n{Fore.CYAN}Удаление Simple Unlocker...{Style.RESET_ALL}")
    
    try:
        if os.path.exists(SU_INSTALL_PATH):
            shutil.rmtree(SU_INSTALL_PATH)
            print(f"{Fore.GREEN}✓ {t('su_removed')}{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.YELLOW}⚠ Simple Unlocker не найден по пути: {SU_INSTALL_PATH}{Style.RESET_ALL}")
            return False
    except Exception as e:
        print(f"{Fore.RED}✗ Ошибка удаления: {e}{Style.RESET_ALL}")
        return False

def print_about():
    """Выводит информацию о программе"""
    while True:
        print_header()
        print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{Style.BRIGHT}{t('about_title').center(60)}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        # Основная информация о программе
        print(f"{Fore.CYAN}{t('about_text')}{Style.RESET_ALL}")
        
        print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{Style.BRIGHT}УПРАВЛЕНИЕ SIMPLE UNLOCKER:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        # Меню управления Simple Unlocker
        about_menu = [
            "1. Установить Simple Unlocker",
            "2. Проверить установку Simple Unlocker",
            "3. Удалить Simple Unlocker",
            "4. Вернуться в главное меню"
        ]
        
        if i18n.get_language() == 'en':
            about_menu = [
                "1. Install Simple Unlocker",
                "2. Check Simple Unlocker Installation",
                "3. Remove Simple Unlocker",
                "4. Return to Main Menu"
            ]
        
        for item in about_menu:
            print(f"{Fore.WHITE}{item}{Style.RESET_ALL}")
        
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        choice = input(f"\n{Fore.CYAN}➤ Выберите действие (1-4): {Style.RESET_ALL}")
        
        if choice == '1':
            if install_simple_unlocker():
                print(f"{Fore.GREEN}✓ Simple Unlocker успешно установлен!{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Ошибка установки Simple Unlocker{Style.RESET_ALL}")
            input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
        
        elif choice == '2':
            check_simple_unlocker()
            input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
        
        elif choice == '3':
            confirm = input(f"{Fore.YELLOW}⚠ Удалить Simple Unlocker? (y/n): {Style.RESET_ALL}").lower()
            if confirm in ['y', 'н', 'д']:
                if remove_simple_unlocker():
                    print(f"{Fore.GREEN}✓ Simple Unlocker удален!{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}✗ Ошибка удаления Simple Unlocker{Style.RESET_ALL}")
            input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
        
        elif choice == '4':
            break
        
        else:
            print(f"\n{Fore.RED}✗ {t('invalid_choice')}{Style.RESET_ALL}")
            time.sleep(1)

# === MURBLOCKER ===

def _murblocker_script_path():
    """Путь к MurBlocker: предпочтение 1.5, иначе 1.4."""
    for name in ("MurBlocker 1.5.py", "MurBlocker 1.4.py"):
        if getattr(sys, "frozen", False):
            path = os.path.join(sys._MEIPASS, name)
        else:
            path = os.path.join(_SCRIPT_DIR, name)
        if os.path.isfile(path):
            return path
    return os.path.join(_SCRIPT_DIR, "MurBlocker 1.5.py")


def _load_murblocker_module():
    """Загружает модуль MurBlocker (1.5 или 1.4)."""
    import importlib.util
    module_path = _murblocker_script_path()
    if not os.path.isfile(module_path):
        raise FileNotFoundError(f"Не найден MurBlocker (1.5 / 1.4): {module_path}")
    spec = importlib.util.spec_from_file_location("murblocker", module_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def start_murblocker_process():
    """Запускает MurBlocker в отдельном процессе без консоли"""
    from gui_utils import get_gui_python_executable, popen_hidden
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = _murblocker_script_path()
    if not os.path.isfile(script_path):
        raise FileNotFoundError(f"Не найден MurBlocker: {script_path}")
    popen_hidden(
        [get_gui_python_executable(), script_path],
        cwd=script_dir,
    )

def run_murblocker():
    """Запускает MurBlocker (в GUI MurTools — вкладка; отдельно — своё окно)"""
    if _is_gui_mode():
        try:
            mb = _load_murblocker_module()
            mb.launch_gui()
        except Exception as e:
            print(f"{Fore.RED}✗ {e}{Style.RESET_ALL}")
        return
    print(f"\n{Fore.CYAN}Запуск MurBlocker...{Style.RESET_ALL}")
    time.sleep(0.5)
    try:
        murblocker = _load_murblocker_module()
        murblocker.launch_gui()
    except FileNotFoundError as e:
        print(f"{Fore.RED}✗ {e}{Style.RESET_ALL}")
        input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.RED}✗ Ошибка запуска MurBlocker: {e}{Style.RESET_ALL}")
        import traceback
        traceback.print_exc()
        input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")

# === КОД WINACTIVATOR (ИСПРАВЛЕННЫЙ) ===

def run_winactivator():
    """Запускает WinActivator"""
    print(f"\n{Fore.CYAN}Запуск WinActivator...{Style.RESET_ALL}")
    time.sleep(1)
    
    def is_admin_wa():
        try:
            return ctypes.windll.shell32.IsUserAnAdmin()
        except:
            return False
    
    def get_windows_info_wa():
        """Получает информацию о Windows"""
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, 
                                r"SOFTWARE\Microsoft\Windows NT\CurrentVersion")
            
            product_name = winreg.QueryValueEx(key, "ProductName")[0]
            release_id = ""
            try:
                release_id = winreg.QueryValueEx(key, "ReleaseId")[0]
            except:
                try:
                    release_id = winreg.QueryValueEx(key, "CurrentBuild")[0]
                except:
                    release_id = "Неизвестно"
            
            winreg.CloseKey(key)
            
            # Определяем редакцию
            edition = "Неизвестно"
            if "Pro" in product_name or "Professional" in product_name:
                edition = "Pro"
            elif "Home" in product_name:
                edition = "Home"
            elif "Education" in product_name:
                edition = "Education"
            elif "Enterprise" in product_name:
                edition = "Enterprise"
            elif "Core" in product_name:
                edition = "Home"
            
            # Определяем версию
            version = "Неизвестно"
            if "Windows 11" in product_name:
                version = "11"
            elif "Windows 10" in product_name:
                version = "10"
            elif "Windows 8.1" in product_name:
                version = "8.1"
            elif "Windows 8" in product_name:
                version = "8"
            elif "Windows 7" in product_name:
                version = "7"
            
            return {
                "version": version,
                "edition": edition,
                "full_name": product_name,
                "release_id": str(release_id)
            }
            
        except Exception as e:
            print(f"{Fore.YELLOW}⚠ Не удалось определить версию Windows: {e}{Style.RESET_ALL}")
            return None
    
    def select_key_for_windows_wa(windows_info):
        """Выбирает ключ продукта"""
        version_keys = {
            '11': {
                'Pro': 'W269N-WFGWX-YVC9B-4J6C9-T83GX',
                'Home': 'TX9XD-98N7V-6WMQ6-BX7FG-H8Q99',
                'Education': 'NW6C2-QMPVW-D7KKK-3GKT6-VCFB2',
                'Enterprise': 'NPPR9-FWDCX-D2C8J-H872K-2YT43'
            },
            '10': {
                'Pro': 'W269N-WFGWX-YVC9B-4J6C9-T83GX',
                'Home': 'TX9XD-98N7V-6WMQ6-BX7FG-H8Q99',
                'Education': 'NW6C2-QMPVW-D7KKK-3GKT6-VCFB2',
                'Enterprise': 'NPPR9-FWDCX-D2C8J-H872K-2YT43'
            },
            '8.1': {
                'Pro': 'GCRJD-8NW9H-F2CDX-CCM8D-9D6T9',
                'Enterprise': 'MHF9N-XY6XB-WVXMC-BTDCT-MKKG7'
            },
            '8': {
                'Pro': 'GCRJD-8NW9H-F2CDX-CCM8D-9D6T9',
                'Enterprise': 'MHF9N-XY6XB-WVXMC-BTDCT-MKKG7'
            },
            '7': {
                'Pro': 'FJ82H-XT6CR-J8D7P-XQJJ2-GPDD4',
                'Enterprise': '33PXH-7Y6KF-2VJC9-XBBR8-HVTHH'
            }
        }
        
        version = windows_info['version']
        edition = windows_info['edition']
        
        if version in version_keys:
            if edition in version_keys[version]:
                return version_keys[version][edition]
            elif 'Pro' in version_keys[version]:
                return version_keys[version]['Pro']
            elif 'Home' in version_keys[version]:
                return version_keys[version]['Home']
            elif list(version_keys[version].keys()):
                return list(version_keys[version].values())[0]
        
        return 'W269N-WFGWX-YVC9B-4J6C9-T83GX'  # Ключ по умолчанию для Windows 10/11 Pro
    
    def print_header_wa():
        os.system('cls' if os.name == 'nt' else 'clear')
        
        header = f"""
    {Fore.WHITE}{'═' * 60}{Style.RESET_ALL}
    {Fore.WHITE}{Style.BRIGHT}
     ███╗   ███╗██╗   ██╗██████╗ ███████╗ ██████╗ ███████╗████████╗
     ████╗ ████║██║   ██║██╔══██╗██╔════╝██╔═══██╗██╔════╝╚══██╔══╝
     ██╔████╔██║██║   ██║██████╔╝███████╗██║   ██║███████    ██║   
     ██║╚██╔╝██║██║   ██║██╔══██╗╚════██║██║   ██║██║        ██║   
     ██║ ╚═╝ ██║╚██████╔╝██║  ██║███████║╚██████╔╝██║        ██║   
     ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝        ╚═╝  
    {Style.RESET_ALL}
    {Fore.YELLOW}{Style.BRIGHT}{'W I N A C T I V A T O R  2.1'.center(60)}{Style.RESET_ALL}
    {Fore.GREEN}{'by BarsikYT'.center(60)}{Style.RESET_ALL}
    {Fore.WHITE}{'═' * 60}{Style.RESET_ALL}
        """
        print(header)
    
    def activate_windows_wa(windows_info, product_key):
        """Процесс активации Windows"""
        print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        print(f"{Fore.GREEN}{Style.Bright}🚀 НАЧИНАЕМ АКТИВАЦИЮ WINDOWS{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        try:
            print(f"\n{Fore.WHITE}📊 Информация о системе:{Style.RESET_ALL}")
            print(f"{Fore.CYAN}  • Версия: {Fore.YELLOW}{windows_info['full_name']}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}  • Редакция: {Fore.YELLOW}{windows_info['edition']}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}  • Сборка: {Fore.YELLOW}{windows_info['release_id']}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}  • Ключ: {Fore.YELLOW}{product_key}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'─' * 40}{Style.RESET_ALL}")
            
            # Шаг 1: Установка ключа
            print(f"\n{Fore.YELLOW}1. Устанавливаем ключ продукта...{Style.RESET_ALL}")
            time.sleep(1)
            
            result = subprocess.run(['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/ipk', product_key], 
                                  capture_output=True, text=True, shell=True)
            
            if result.returncode == 0 or "Product key installed successfully" in result.stdout:
                print(f"{Fore.GREEN}   ✓ Ключ продукта установлен{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}   ⚠ Пробуем альтернативный метод...{Style.RESET_ALL}")
                os.system(f'slmgr /ipk {product_key}')
            
            time.sleep(2)
            
            # Шаг 2: Настройка KMS сервера
            print(f"\n{Fore.YELLOW}2. Настраиваем KMS сервер...{Style.RESET_ALL}")
            time.sleep(1)
            
            kms_servers = ['kms.digiboy.ir', 'kms8.msguides.com', 'kms.lotro.cc']
            
            for kms_server in kms_servers:
                try:
                    result = subprocess.run(['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/skms', kms_server],
                                          capture_output=True, text=True, shell=True, timeout=10)
                    
                    if result.returncode == 0 or "Key Management Service machine name set to" in result.stdout:
                        print(f"{Fore.GREEN}   ✓ KMS сервер настроен: {kms_server}{Style.RESET_ALL}")
                        break
                except:
                    continue
            else:
                print(f"{Fore.YELLOW}   ⚠ Пробуем альтернативный метод...{Style.RESET_ALL}")
                os.system('slmgr /skms kms.digiboy.ir')
            
            time.sleep(2)
            
            # Шаг 3: Активация
            print(f"\n{Fore.YELLOW}3. Активируем Windows...{Style.RESET_ALL}")
            time.sleep(1)
            
            result = subprocess.run(['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/ato'],
                                  capture_output=True, text=True, shell=True, timeout=30)
            
            if result.returncode == 0 or "Product activated successfully" in result.stdout:
                print(f"{Fore.GREEN}   ✓ Windows успешно активирована!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}   ⚠ Пробуем альтернативный метод...{Style.RESET_ALL}")
                os.system('slmgr /ato')
            
            time.sleep(2)
            
            # Шаг 4: Проверка активации
            print(f"\n{Fore.YELLOW}4. Проверяем статус активации...{Style.RESET_ALL}")
            time.sleep(1)
            
            result = subprocess.run(['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/xpr'],
                                  capture_output=True, text=True, shell=True, timeout=10)
            
            print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}{Style.Bright}✅ АКТИВАЦИЯ ЗАВЕРШЕНА!{Style.RESET_ALL}")
            
            if result.stdout:
                print(f"\n{Fore.YELLOW}Результат проверки:{Style.RESET_ALL}")
                print(f"{Fore.WHITE}{result.stdout}{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.YELLOW}Для проверки статуса выполните вручную:{Style.RESET_ALL}")
                print(f"{Fore.WHITE}slmgr /xpr{Style.RESET_ALL}")
            
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            
            return True
            
        except Exception as e:
            print(f"\n{Fore.RED}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.RED}{Style.Bright}✗ ОШИБКА АКТИВАЦИИ:{Style.RESET_ALL}")
            print(f"{Fore.WHITE}{e}{Style.RESET_ALL}")
            print(f"{Fore.RED}{'═' * 60}{Style.RESET_ALL}")
            return False
    
    def manual_activation_wa():
        """Ручная активация"""
        print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{Style.Bright}📝 РУЧНАЯ АКТИВАЦИЯ{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        windows_versions = {
            '1': ("Windows 11 Pro", "W269N-WFGWX-YVC9B-4J6C9-T83GX"),
            '2': ("Windows 11 Home", "TX9XD-98N7V-6WMQ6-BX7FG-H8Q99"),
            '3': ("Windows 11 Education", "NW6C2-QMPVW-D7KKK-3GKT6-VCFB2"),
            '4': ("Windows 11 Enterprise", "NPPR9-FWDCX-D2C8J-H872K-2YT43"),
            '5': ("Windows 10 Pro", "W269N-WFGWX-YVC9B-4J6C9-T83GX"),
            '6': ("Windows 10 Home", "TX9XD-98N7V-6WMQ6-BX7FG-H8Q99"),
            '7': ("Windows 10 Education", "NW6C2-QMPVW-D7KKK-3GKT6-VCFB2"),
            '8': ("Windows 10 Enterprise", "NPPR9-FWDCX-D2C8J-H872K-2YT43")
        }
        
        print(f"\n{Fore.YELLOW}Выберите версию Windows:{Style.RESET_ALL}")
        for key, (name, _) in windows_versions.items():
            print(f"{Fore.WHITE}[{Fore.GREEN}{key}{Fore.WHITE}] {name}{Style.RESET_ALL}")
        
        print(f"{Fore.CYAN}{'─' * 40}{Style.RESET_ALL}")
        choice = input(f"\n{Fore.CYAN}➤ Ваш выбор: {Style.RESET_ALL}")
        
        if choice in windows_versions:
            version_name, product_key = windows_versions[choice]
            
            print(f"\n{Fore.YELLOW}Выбрана версия: {version_name}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Ключ: {product_key}{Style.RESET_ALL}")
            
            confirm = input(f"\n{Fore.YELLOW}➤ Активировать {version_name}? (y/n): {Style.RESET_ALL}").lower()
            
            if confirm in ['y', 'н', 'д']:
                windows_info = {
                    "version": "10" if "10" in version_name else "11",
                    "edition": version_name.split()[-1],
                    "full_name": version_name,
                    "release_id": "Неизвестно"
                }
                
                return activate_windows_wa(windows_info, product_key)
            else:
                print(f"{Fore.YELLOW}⚠ Активация отменена{Style.RESET_ALL}")
                return False
        else:
            print(f"{Fore.RED}✗ Неверный выбор{Style.RESET_ALL}")
            return False
    
    def check_activation_status_wa():
        """Проверяет статус активации"""
        print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{Style.Bright}📊 ПРОВЕРКА СТАТУСА АКТИВАЦИИ{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
        
        try:
            result = subprocess.run(['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/xpr'],
                                  capture_output=True, text=True, shell=True, timeout=10)
            
            if result.stdout:
                print(f"\n{Fore.WHITE}{result.stdout}{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.YELLOW}Не удалось получить информацию{Style.RESET_ALL}")
                print(f"{Fore.WHITE}Попробуйте выполнить вручную: slmgr /xpr{Style.RESET_ALL}")
            
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            
        except Exception as e:
            print(f"\n{Fore.RED}Ошибка: {e}{Style.RESET_ALL}")
    
    def main_winactivator():
        """Главная функция WinActivator"""
        
        while True:
            print_header_wa()
            
            # Получаем информацию о системе
            windows_info = get_windows_info_wa()
            
            if windows_info:
                print(f"\n{Fore.GREEN}{'═' * 60}{Style.RESET_ALL}")
                print(f"{Fore.YELLOW}{Style.BRIGHT}📊 ОБНАРУЖЕННАЯ СИСТЕМА:{Style.RESET_ALL}")
                print(f"{Fore.GREEN}{'═' * 60}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}  • Версия: {Fore.YELLOW}{windows_info['full_name']}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}  • Редакция: {Fore.YELLOW}{windows_info['edition']}{Style.RESET_ALL}")
                print(f"{Fore.CYAN}  • Сборка: {Fore.YELLOW}{windows_info['release_id']}{Style.RESET_ALL}")
                print(f"{Fore.GREEN}{'═' * 60}{Style.RESET_ALL}")
            
            print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{Style.BRIGHT}📋 ВЫБЕРИТЕ ДЕЙСТВИЕ:{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            
            print(f"{Fore.WHITE}[{Fore.GREEN}1{Fore.WHITE}] {Fore.YELLOW}Активировать автоматически{Style.RESET_ALL}")
            print(f"{Fore.WHITE}[{Fore.GREEN}2{Fore.WHITE}] {Fore.YELLOW}Выбрать версию вручную{Style.RESET_ALL}")
            print(f"{Fore.WHITE}[{Fore.GREEN}3{Fore.WHITE}] {Fore.YELLOW}Проверить статус активации{Style.RESET_ALL}")
            print(f"{Fore.WHITE}[{Fore.GREEN}4{Fore.WHITE}] {Fore.RED}Выход в главное меню{Style.RESET_ALL}")
            
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            
            choice = input(f"\n{Fore.CYAN}➤ Ваш выбор: {Style.RESET_ALL}")
            
            if choice == '1':
                if windows_info:
                    product_key = select_key_for_windows_wa(windows_info)
                    if product_key:
                        print(f"\n{Fore.YELLOW}Найден ключ: {product_key}{Style.RESET_ALL}")
                        confirm = input(f"\n{Fore.YELLOW}➤ Начать автоматическую активацию? (y/n): {Style.RESET_ALL}").lower()
                        
                        if confirm in ['y', 'н', 'д']:
                            if activate_windows_wa(windows_info, product_key):
                                input(f"\n{Fore.YELLOW}Нажмите Enter для продолжения...{Style.RESET_ALL}")
                    else:
                        print(f"\n{Fore.RED}✗ Не удалось подобрать ключ для вашей системы{Style.RESET_ALL}")
                        print(f"{Fore.YELLOW}Попробуйте ручную активацию{Style.RESET_ALL}")
                else:
                    print(f"\n{Fore.RED}✗ Не удалось определить версию Windows{Style.RESET_ALL}")
                    print(f"{Fore.YELLOW}Попробуйте ручную активацию{Style.RESET_ALL}")
            
            elif choice == '2':
                manual_activation_wa()
                input(f"\n{Fore.YELLOW}Нажмите Enter для продолжения...{Style.RESET_ALL}")
            
            elif choice == '3':
                check_activation_status_wa()
                input(f"\n{Fore.YELLOW}Нажмите Enter для продолжения...{Style.RESET_ALL}")
            
            elif choice == '4':
                print(f"\n{Fore.CYAN}Возврат в главное меню...{Style.RESET_ALL}")
                break
            
            else:
                print(f"\n{Fore.RED}✗ Неверный выбор{Style.RESET_ALL}")
                time.sleep(1)
    
    # Запускаем WinActivator
    main_winactivator()

def change_language_mt():
    """Смена языка в MurTools"""
    print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{Style.BRIGHT}🌐 ВЫБОР ЯЗЫКА / LANGUAGE SELECTION{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}[{Fore.GREEN}1{Fore.WHITE}] {Fore.YELLOW}Русский (Russian){Style.RESET_ALL}")
    print(f"{Fore.WHITE}[{Fore.GREEN}2{Fore.WHITE}] {Fore.YELLOW}English (English){Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
    
    choice = input(f"{Fore.CYAN}➤ Выберите язык / Select language (1-2): {Style.RESET_ALL}")
    
    if choice == '1':
        i18n.set_language('ru')
        print(f"{Fore.GREEN}✓ Язык изменен на русский{Style.RESET_ALL}")
    elif choice == '2':
        i18n.set_language('en')
        print(f"{Fore.GREEN}✓ Language changed to English{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}✗ Неверный выбор / Invalid choice{Style.RESET_ALL}")


# === WINACTIVATOR (общая логика для CLI и GUI) ===

WINACTIVATOR_MANUAL = [
    ("Windows 11 Pro", "W269N-WFGWX-YVC9B-4J6C9-T83GX", "11", "Pro"),
    ("Windows 11 Home", "TX9XD-98N7V-6WMQ6-BX7FG-H8Q99", "11", "Home"),
    ("Windows 11 Education", "NW6C2-QMPVW-D7KKK-3GKT6-VCFB2", "11", "Education"),
    ("Windows 11 Enterprise", "NPPR9-FWDCX-D2C8J-H872K-2YT43", "11", "Enterprise"),
    ("Windows 10 Pro", "W269N-WFGWX-YVC9B-4J6C9-T83GX", "10", "Pro"),
    ("Windows 10 Home", "TX9XD-98N7V-6WMQ6-BX7FG-H8Q99", "10", "Home"),
    ("Windows 10 Education", "NW6C2-QMPVW-D7KKK-3GKT6-VCFB2", "10", "Education"),
    ("Windows 10 Enterprise", "NPPR9-FWDCX-D2C8J-H872K-2YT43", "10", "Enterprise"),
]


def winactivator_get_windows_info():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Windows NT\CurrentVersion",
        )
        product_name = winreg.QueryValueEx(key, "ProductName")[0]
        try:
            release_id = winreg.QueryValueEx(key, "ReleaseId")[0]
        except OSError:
            try:
                release_id = winreg.QueryValueEx(key, "CurrentBuild")[0]
            except OSError:
                release_id = "?"
        winreg.CloseKey(key)

        edition = "Unknown"
        if "Pro" in product_name or "Professional" in product_name:
            edition = "Pro"
        elif "Home" in product_name:
            edition = "Home"
        elif "Education" in product_name:
            edition = "Education"
        elif "Enterprise" in product_name:
            edition = "Enterprise"
        elif "Core" in product_name:
            edition = "Home"

        version = "?"
        if "Windows 11" in product_name:
            version = "11"
        elif "Windows 10" in product_name:
            version = "10"
        elif "Windows 8.1" in product_name:
            version = "8.1"
        elif "Windows 8" in product_name:
            version = "8"
        elif "Windows 7" in product_name:
            version = "7"

        return {
            "version": version,
            "edition": edition,
            "full_name": product_name,
            "release_id": str(release_id),
        }
    except Exception:
        return None


def winactivator_select_key(windows_info):
    version_keys = {
        '11': {
            'Pro': 'W269N-WFGWX-YVC9B-4J6C9-T83GX',
            'Home': 'TX9XD-98N7V-6WMQ6-BX7FG-H8Q99',
            'Education': 'NW6C2-QMPVW-D7KKK-3GKT6-VCFB2',
            'Enterprise': 'NPPR9-FWDCX-D2C8J-H872K-2YT43',
        },
        '10': {
            'Pro': 'W269N-WFGWX-YVC9B-4J6C9-T83GX',
            'Home': 'TX9XD-98N7V-6WMQ6-BX7FG-H8Q99',
            'Education': 'NW6C2-QMPVW-D7KKK-3GKT6-VCFB2',
            'Enterprise': 'NPPR9-FWDCX-D2C8J-H872K-2YT43',
        },
    }
    version = windows_info['version']
    edition = windows_info['edition']
    if version in version_keys:
        if edition in version_keys[version]:
            return version_keys[version][edition]
        for fallback in ('Pro', 'Home'):
            if fallback in version_keys[version]:
                return version_keys[version][fallback]
    return 'W269N-WFGWX-YVC9B-4J6C9-T83GX'


def winactivator_activate(windows_info, product_key, log_fn=None):
    def log(msg):
        if log_fn:
            log_fn(msg)

    try:
        log(f"Система: {windows_info['full_name']}")
        log(f"Ключ: {product_key}")
        log("1/4 Установка ключа...")
        result = subprocess.run(
            ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/ipk', product_key],
            capture_output=True, text=True,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
        )
        if result.returncode != 0 and "successfully" not in (result.stdout or "").lower():
            log("   Альтернативный метод...")
            subprocess.run(
                ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/ipk', product_key],
                creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
            )
        else:
            log("   Ключ установлен")

        log("2/4 Настройка KMS...")
        for kms in ('kms.digiboy.ir', 'kms8.msguides.com', 'kms.lotro.cc'):
            result = subprocess.run(
                ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/skms', kms],
                capture_output=True, text=True, timeout=15,
                creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
            )
            if result.returncode == 0 or "set to" in (result.stdout or "").lower():
                log(f"   KMS: {kms}")
                break

        log("3/4 Активация...")
        subprocess.run(
            ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/ato'],
            capture_output=True, text=True, timeout=30,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
        )
        log("4/4 Проверка...")
        result = subprocess.run(
            ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/xpr'],
            capture_output=True, text=True, timeout=15,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
        )
        if result.stdout:
            log(result.stdout.strip())
        log("Активация завершена.")
        return True
    except Exception as e:
        log(f"Ошибка: {e}")
        return False


def winactivator_check_status(log_fn=None):
    try:
        result = subprocess.run(
            ['cscript', '//nologo', r'C:\Windows\System32\slmgr.vbs', '/xpr'],
            capture_output=True, text=True, timeout=15,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0),
        )
        text = (result.stdout or result.stderr or "Нет данных").strip()
        if log_fn:
            log_fn(text)
        return text
    except Exception as e:
        if log_fn:
            log_fn(str(e))
        return str(e)


def launch_cli():
    """Консольный режим MurTools"""
    if not is_admin():
        run_as_admin(gui=False)
        return
    main()


def launch_gui():
    """Графический режим MurTools"""
    if not is_admin():
        run_as_admin(gui=True)
        return

    from gui_utils import hide_console, apply_window_icon
    hide_console()

    try:
        import customtkinter as ctk
        from tkinter import messagebox
        import threading
    except ImportError:
        print("Установите customtkinter: pip install customtkinter")
        launch_cli()
        return

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    ACCENT = "#6366f1"
    ACCENT_HOVER = "#4f46e5"
    CARD = "#1e293b"
    SIDEBAR = "#0f172a"
    LOG_BG = "#111827"

    class WinActivatorPanel(ctk.CTkFrame):
        def __init__(self, parent, root):
            super().__init__(parent, fg_color="transparent")
            self.root = root
            self.pack(fill="both", expand=True)
            self._build()

        def _build(self):
            for w in self.winfo_children():
                w.destroy()
            self.grid_columnconfigure(0, weight=1)
            self.grid_rowconfigure(4, weight=1)

            self.info = winactivator_get_windows_info()
            info_text = (
                f"{self.info['full_name']}\n"
                f"{t_gui('wa_system')}: {self.info['edition']} | Build {self.info['release_id']}"
                if self.info else "Windows: ?"
            )
            ctk.CTkLabel(self, text=info_text, justify="left", font=ctk.CTkFont(size=13)).grid(
                row=0, column=0, padx=20, pady=(16, 8), sticky="w",
            )

            self.version_var = ctk.StringVar(value=WINACTIVATOR_MANUAL[0][0])
            ctk.CTkOptionMenu(
                self, variable=self.version_var,
                values=[x[0] for x in WINACTIVATOR_MANUAL],
                width=400, fg_color=CARD,
            ).grid(row=1, column=0, padx=20, pady=8, sticky="w")

            btn_frame = ctk.CTkFrame(self, fg_color="transparent")
            btn_frame.grid(row=2, column=0, padx=20, pady=8, sticky="w")
            ctk.CTkButton(
                btn_frame, text=t_gui('wa_auto'), fg_color=ACCENT, hover_color=ACCENT_HOVER,
                command=self._auto_activate,
            ).pack(side="left", padx=(0, 8))
            ctk.CTkButton(
                btn_frame, text=t_gui('wa_manual'), fg_color=CARD, hover_color=ACCENT,
                command=self._manual_activate,
            ).pack(side="left", padx=8)
            ctk.CTkButton(
                btn_frame, text=t_gui('wa_check'), fg_color=CARD, hover_color=ACCENT,
                command=self._check,
            ).pack(side="left", padx=8)

            ctk.CTkLabel(self, text=t_gui('wa_log'), anchor="w").grid(row=3, column=0, padx=20, pady=(8, 4), sticky="w")
            self.log_box = ctk.CTkTextbox(self, fg_color=LOG_BG, font=ctk.CTkFont(family="Consolas", size=12))
            self.log_box.grid(row=4, column=0, padx=20, pady=(0, 16), sticky="nsew")

        def rebuild(self):
            self._build()

        def _log(self, msg):
            self.log_box.insert("end", msg + "\n")
            self.log_box.see("end")

        def _run(self, task):
            def worker():
                try:
                    task()
                except Exception as e:
                    self.root.after(0, lambda: self._log(f"{t_gui('error')}: {e}"))
            threading.Thread(target=worker, daemon=True).start()

        def _auto_activate(self):
            if not self.info:
                messagebox.showerror(t_gui('error'), "Windows info unavailable")
                return
            if not messagebox.askyesno(t_gui('confirm'), t_gui('wa_confirm')):
                return
            key = winactivator_select_key(self.info)

            def task():
                self.root.after(0, lambda: self._log("--- Auto ---"))
                winactivator_activate(self.info, key, log_fn=lambda m: self.root.after(0, lambda x=m: self._log(x)))

            self._run(task)

        def _manual_activate(self):
            if not messagebox.askyesno(t_gui('confirm'), t_gui('wa_confirm')):
                return
            name = self.version_var.get()
            match = next((x for x in WINACTIVATOR_MANUAL if x[0] == name), None)
            if not match:
                return
            _, key, ver, edition = match
            info = {"full_name": name, "version": ver, "edition": edition, "release_id": "?"}

            def task():
                self.root.after(0, lambda: self._log(f"--- {name} ---"))
                winactivator_activate(info, key, log_fn=lambda m: self.root.after(0, lambda x=m: self._log(x)))

            self._run(task)

        def _check(self):
            def task():
                self.root.after(0, lambda: self._log("--- Status ---"))
                winactivator_check_status(log_fn=lambda m: self.root.after(0, lambda x=m: self._log(x)))
            self._run(task)

    class AboutPanel(ctk.CTkFrame):
        def __init__(self, parent):
            super().__init__(parent, fg_color="transparent")
            self.pack(fill="both", expand=True)
            self._build()

        def _build(self):
            for w in self.winfo_children():
                w.destroy()
            self.grid_columnconfigure(0, weight=1)
            self.grid_rowconfigure(0, weight=1)

            text = ctk.CTkTextbox(self, fg_color=LOG_BG, font=ctk.CTkFont(size=12))
            text.grid(row=0, column=0, padx=20, pady=(16, 10), sticky="nsew")
            text.insert("1.0", t('about_text').strip())
            text.configure(state="disabled")

            btns = ctk.CTkFrame(self, fg_color="transparent")
            btns.grid(row=1, column=0, padx=20, pady=(0, 16), sticky="ew")
            for label, cmd in (
                (t_gui('su_install'), self._install),
                (t_gui('su_check'), self._check),
                (t_gui('su_remove'), self._remove),
            ):
                ctk.CTkButton(btns, text=label, fg_color=CARD, hover_color=ACCENT, command=cmd).pack(
                    side="left", padx=6,
                )

        def rebuild(self):
            self._build()

        def _install(self):
            if install_simple_unlocker():
                messagebox.showinfo(t_gui('done'), t('su_success'))
            else:
                messagebox.showerror(t_gui('error'), "Install failed")

        def _check(self):
            ok = check_simple_unlocker()
            messagebox.showinfo(t_gui('done'), t('su_exists') if ok else t('su_not_found'))

        def _remove(self):
            if messagebox.askyesno(t_gui('confirm'), t_gui('su_remove') + "?"):
                remove_simple_unlocker()

    class SimpleUnlockerPanel(ctk.CTkFrame):
        def __init__(self, parent, root):
            super().__init__(parent, fg_color="transparent")
            self.root = root
            self.pack(fill="both", expand=True)
            self._build()

        def _build(self):
            for w in self.winfo_children():
                w.destroy()
            box = ctk.CTkFrame(self, fg_color=CARD, corner_radius=16)
            box.pack(fill="both", expand=True, padx=24, pady=24)
            ctk.CTkLabel(
                box, text=t_gui('card_su_info'), font=ctk.CTkFont(size=22, weight="bold"), anchor="w",
            ).pack(anchor="w", padx=24, pady=(24, 8))
            ctk.CTkLabel(
                box, text=t_gui('card_su_info_desc'), text_color="#94a3b8", anchor="w",
            ).pack(anchor="w", padx=24, pady=(0, 12))
            ctk.CTkLabel(
                box, text=t_gui('su_bullets'), justify="left", anchor="w",
            ).pack(anchor="w", padx=24, pady=(0, 20))
            ctk.CTkButton(
                box, text=t_gui('card_su_run'), height=44, fg_color="#0ea5e9", hover_color=ACCENT_HOVER,
                command=self._run_su,
            ).pack(anchor="w", padx=24, pady=(0, 24))

        def rebuild(self):
            self._build()

        def _run_su(self):
            if not os.path.exists(SU_EXE_PATH):
                messagebox.showwarning(t_gui('error'), t_gui('su_not_installed'))
                return
            try:
                from gui_utils import popen_hidden
                popen_hidden([SU_EXE_PATH])
            except Exception as e:
                messagebox.showerror(t_gui('error'), str(e))

    class MurToolsApp(ctk.CTk):
        def __init__(self):
            super().__init__()
            self.geometry("1040x740")
            self.minsize(940, 660)
            self.configure(fg_color="#0b1220")
            apply_window_icon(self, "murtools")
            self._murblocker_ui = None
            self._wa_panel = None
            self._su_panel = None
            self._about_panel = None
            self._build_ui()

        def _build_ui(self):
            self.title(t_gui('window_title'))
            if hasattr(self, "_shell") and self._shell.winfo_exists():
                self._shell.destroy()

            self._shell = ctk.CTkFrame(self, fg_color="transparent")
            self._shell.pack(fill="both", expand=True)
            self._shell.grid_columnconfigure(1, weight=1)
            self._shell.grid_rowconfigure(0, weight=1)

            sidebar = ctk.CTkFrame(self._shell, width=200, corner_radius=0, fg_color=SIDEBAR)
            sidebar.grid(row=0, column=0, sticky="nsew")
            sidebar.grid_rowconfigure(4, weight=1)

            icon_path = __import__("gui_utils").get_icon_path("murtools")
            if icon_path and icon_path.lower().endswith(".png"):
                try:
                    self._logo_img = ctk.CTkImage(light_image=icon_path, dark_image=icon_path, size=(44, 44))
                    ctk.CTkLabel(sidebar, image=self._logo_img, text="").grid(row=0, column=0, padx=20, pady=(24, 4))
                except Exception:
                    ctk.CTkLabel(
                        sidebar, text="MurTools", font=ctk.CTkFont(size=24, weight="bold"), text_color=ACCENT,
                    ).grid(row=0, column=0, padx=20, pady=(24, 4), sticky="w")
            else:
                ctk.CTkLabel(
                    sidebar, text="MurTools", font=ctk.CTkFont(size=24, weight="bold"), text_color=ACCENT,
                ).grid(row=0, column=0, padx=20, pady=(24, 4), sticky="w")

            self._subtitle_lbl = ctk.CTkLabel(
                sidebar, text=t_gui('subtitle'), text_color="#94a3b8", font=ctk.CTkFont(size=12),
            )
            self._subtitle_lbl.grid(row=1, column=0, padx=20, pady=(0, 2), sticky="w")
            self._version_lbl = ctk.CTkLabel(
                sidebar, text=t('version'), text_color="#64748b", font=ctk.CTkFont(size=11),
            )
            self._version_lbl.grid(row=2, column=0, padx=20, pady=(0, 12), sticky="w")

            admin = t_gui('admin_ok') if is_admin() else t_gui('no_admin')
            self._admin_lbl = ctk.CTkLabel(
                sidebar, text=f"● {admin}",
                text_color="#22c55e" if is_admin() else "#ef4444",
            )
            self._admin_lbl.grid(row=5, column=0, padx=20, pady=8, sticky="w")

            self._lang_menu = ctk.CTkOptionMenu(
                sidebar, values=list(i18n.LANG_OPTIONS.values()),
                command=self._on_language, width=160, fg_color=CARD,
                button_color=ACCENT, button_hover_color=ACCENT_HOVER,
            )
            self._lang_menu.set(i18n.CODE_TO_LABEL[i18n.get_language()])
            self._lang_menu.grid(row=6, column=0, padx=20, pady=4, sticky="ew")

            ctk.CTkButton(
                sidebar, text=t_gui('exit'), fg_color="#334155", hover_color="#475569",
                command=self.destroy,
            ).grid(row=7, column=0, padx=20, pady=(4, 20), sticky="ew")

            self.tabs = ctk.CTkTabview(
                self._shell,
                fg_color="#0b1220",
                segmented_button_fg_color=SIDEBAR,
                segmented_button_selected_color=ACCENT,
                segmented_button_unselected_color=CARD,
            )
            self.tabs.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=12)

            tab_mb = self.tabs.add(t_gui('tab_murblocker'))
            tab_wa = self.tabs.add(t_gui('tab_winactivator'))
            tab_su = self.tabs.add(t_gui('tab_su'))
            tab_about = self.tabs.add(t_gui('tab_about'))

            for tab in (tab_mb, tab_wa, tab_su, tab_about):
                tab.grid_columnconfigure(0, weight=1)
                tab.grid_rowconfigure(0, weight=1)

            try:
                mb_mod = _load_murblocker_module()
                self._murblocker_ui = mb_mod.embed_murblocker(tab_mb, self)
            except Exception as e:
                ctk.CTkLabel(tab_mb, text=str(e), text_color="#ef4444").pack(padx=20, pady=20)
                self._murblocker_ui = None

            self._wa_panel = WinActivatorPanel(tab_wa, self)
            self._su_panel = SimpleUnlockerPanel(tab_su, self)
            self._about_panel = AboutPanel(tab_about)

        def _on_language(self, label):
            i18n.set_language_from_label(label)
            self._build_ui()
            messagebox.showinfo(t_gui('done'), t_gui('lang_changed'))

    MurToolsApp().mainloop()


def main():
    """Главная функция MurTools (консоль)"""
    
    # Проверяем права администратора
    if not is_admin():
        run_as_admin(gui=False)
        return
    
    while True:
        print_header()
        print_menu()
        
        choice = input(f"\n{Fore.CYAN}➤ Выберите действие (0-6): {Style.RESET_ALL}")
        
        if choice == '1':
            run_murblocker()
        
        elif choice == '2':
            run_winactivator()
        
        elif choice == '3':
            print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{Style.BRIGHT}SIMPLE UNLOCKER - ИНФОРМАЦИЯ{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}Simple Unlocker - мощный инструмент для:{Style.RESET_ALL}")
            print(f"{Fore.CYAN}• Удаления вирусов и вредоносного ПО{Style.RESET_ALL}")
            print(f"{Fore.CYAN}• Разблокировки занятых файлов{Style.RESET_ALL}")
            print(f"{Fore.CYAN}• Очистки системы от блокирующих процессов{Style.RESET_ALL}")
            print(f"{Fore.CYAN}• Управления запущенными процессами{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Для использования необходимо:{Style.RESET_ALL}")
            print(f"{Fore.WHITE}1. Установить через пункт 'О программе' > 'Установить Simple Unlocker'{Style.RESET_ALL}")
            print(f"{Fore.WHITE}2. Запустить через пункт 4{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            input(f"\n{Fore.YELLOW}Нажмите Enter для продолжения...{Style.RESET_ALL}")
        
        elif choice == '4':
            if run_simple_unlocker():
                print(f"{Fore.GREEN}✓ Simple Unlocker запущен!{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Не удалось запустить Simple Unlocker{Style.RESET_ALL}")
            input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
        
        elif choice == '5':
            print_about()
        
        elif choice == '6':
            change_language_mt()
            input(f"\n{Fore.YELLOW}{t('press_enter')}{Style.RESET_ALL}")
        
        elif choice == '0':
            print(f"\n{Fore.GREEN}{'═' * 60}{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}{Style.BRIGHT}👋 Спасибо за использование MurTools!{Style.RESET_ALL}")
            print(f"{Fore.GREEN}{'═' * 60}{Style.RESET_ALL}")
            time.sleep(2)
            sys.exit()
        
        else:
            print(f"\n{Fore.RED}✗ {t('invalid_choice')}{Style.RESET_ALL}")
            time.sleep(1)

if __name__ == "__main__":
    try:
        if len(sys.argv) > 1 and sys.argv[1] in ("--cli", "-c", "cli"):
            launch_cli()
        else:
            launch_gui()
    except KeyboardInterrupt:
        sys.exit()
    except Exception as e:
        if _is_gui_mode():
            try:
                import tkinter as tk
                from tkinter import messagebox
                root = tk.Tk()
                root.withdraw()
                messagebox.showerror("MurTools", str(e))
                root.destroy()
            except Exception:
                pass
        else:
            print(f"\n{Fore.RED}✗ Критическая ошибка: {e}{Style.RESET_ALL}")
            import traceback
            traceback.print_exc()
            input(f"\n{Fore.YELLOW}Нажмите Enter для выхода...{Style.RESET_ALL}")
        sys.exit(1)