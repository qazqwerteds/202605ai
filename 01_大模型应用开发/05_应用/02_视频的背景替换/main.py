"""
视频背景替换系统与语音记录系统的入口点
"""
import sys

from apps.guis import MeetingApplication
app = MeetingApplication()  # 传递命令行


code = app.exec() # 等待Qt的所有窗体关闭

sys.exit(code)  # 正常结束程序

