import ctypes
from ctypes import wintypes

# 加载 user32.dll
user32 = ctypes.windll.user32
kernel32 = ctypes.windll.kernel32

# 定义常量
MAX_TITLE_LENGTH = 256
MAX_CLASS_NAME = 256


def find_window_by_title(window_title, class_name=None):
    """
    通过窗口标题和/或类名查找窗口
    :param window_title: 窗口标题（支持部分匹配需要自己实现）
    :param class_name: 窗口类名（可选）
    :return: 窗口句柄 HWND，找不到返回 None
    """
    # FindWindowW 支持 Unicode
    FindWindowW = user32.FindWindowW
    FindWindowW.argtypes = (wintypes.LPCWSTR, wintypes.LPCWSTR)
    FindWindowW.restype = wintypes.HWND
    
    # 如果提供了类名，使用类名查找
    if class_name:
        hwnd = FindWindowW(class_name, window_title)
    else:
        hwnd = FindWindowW(None, window_title)
    
    return hwnd if hwnd else None

# 使用示例
hwnd = find_window_by_title("无标题 - Notepad")
if hwnd:
    print(f"找到窗口，句柄: {hwnd}")
else:
    print("未找到窗口")