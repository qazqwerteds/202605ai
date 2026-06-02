import ctypes
from ctypes import wintypes

# 1. 加载 Windows API 的动态链接库
user32 = ctypes.windll.user32

# 2. 定义回调函数类型
#    WNDENUMPROC 描述了回调函数的签名：输入 HWND 和 LPARAM，返回一个布尔值[citation:5][citation:7]
WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

# 3. 定义并实现回调函数
def enum_window_proc(hwnd, lParam):
    """每当 EnumWindows 找到一个窗口时，此函数就会被调用"""
    # 检查窗口是否可见（隐藏的窗口通常可以忽略）
    if user32.IsWindowVisible(hwnd):
        # 获取窗口标题的长度
        length = user32.GetWindowTextLengthW(hwnd)
        # 创建一个缓冲区来接收标题文本
        buffer = ctypes.create_unicode_buffer(length + 1)
        # 获取窗口标题
        user32.GetWindowTextW(hwnd, buffer, length + 1)
        
        # 如果标题不为空，则打印出来
        if buffer.value:
            print(f"窗口句柄: {hwnd}, 标题: {buffer.value}")
            
        buffer_size = 256
        buffer = ctypes.create_unicode_buffer(buffer_size)
        # 调用 GetClassNameW
        result = user32.GetClassNameW(hwnd, buffer, buffer_size)
        if result > 0:
            print("\t|-", buffer.value)
            
        # 隐藏窗体
        # user32.ShowWindow(hwnd, 6)  # 慎用。隐藏窗体后，  5显示  6最小化窗体
    # 返回 True 继续枚举，返回 False 则停止枚举[citation:1]
    return True

# 4. 为回调函数创建 C 兼容的函数指针
enum_proc = WNDENUMPROC(enum_window_proc)

# 5. 调用 EnumWindows 函数
print("开始枚举所有窗口...")
result = user32.EnumWindows(enum_proc, 0)

if result:
    print("枚举完成。")
else:
    print("枚举失败或提前终止。")