from qtapp.gui.videoapp import VideoApp
import sys

app = VideoApp()
# Qt应用，需要等待处理系统的消息（鼠标，键盘，系统）
status = app.exec()  # 阻塞（死循环：接受系统的消息）: 返回状态码
# 应用接触，退出程序
print("优雅结束程序")
sys.exit(status) 

