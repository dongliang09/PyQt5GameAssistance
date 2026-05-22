import win32gui

def enum_callback(hwnd, flash_windows):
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
        flash_windows.append(hwnd)


def scan_flash_windows():
    flash_windows = []
    win32gui.EnumWindows(enum_callback, flash_windows)

    print("\nFound Flash HWNDs:")
    for hwnd in flash_windows:
        print(hwnd)

    return flash_windows