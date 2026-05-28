import win32gui
from models import GameAccount 

def enum_callback(hwnd, game_accounts):
    if not win32gui.IsWindowVisible(hwnd):
        return

    title = win32gui.GetWindowText(hwnd)
    cls = win32gui.GetClassName(hwnd)

    print(f"HWND={hwnd} CLASS={cls} TITLE={title}")

    if (
        "ShockwaveFlash" in cls
        or "Adobe Flash Player" in title
        or "flashplayer" in title.lower()
    ):
        game_accounts.append(GameAccount(hwnd, title))


def scan_flash_windows():
    game_accounts = []
    win32gui.EnumWindows(enum_callback, game_accounts)

    print("\nFound Flash HWNDs:")
    for hwnd in game_accounts:
        print(hwnd)

    return game_accounts