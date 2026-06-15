from PySide6.QtWidgets import QDialog
from PySide6.QtGui import QImage,QPixmap
from .meetingui import Ui_meeting
from apps.devs import MeetingVideo
from PySide6.QtCore import Signal
class MeetingDialog(QDialog):
    sig_backtype = Signal(int) # 定义背景切换的信号
    def __init__(self):
        super(MeetingDialog,self).__init__()
        # 可以完成初始化扩展
        ################### UI界面的初始化
        self.ui = Ui_meeting()
        self.ui.setupUi(self)
        self.ui.buttonGroup.buttonClicked.connect(self.changeBackground)
        self.ui.btnBack1.setChecked(True)  # 设置按钮为选择状态
        ################### 视频采集任务

        self.video_task = MeetingVideo()
        self.video_task.start()  # start只能调用一次
        self.video_task.sig_video.connect(self.show_video)
        # 界面
        self.sig_backtype.connect(self.video_task.recvBackgroundType)  # ✓        
        self.show()

    # 扩展槽函数，事件函数
    def closeEvent(self,e):
        # 当窗体关闭的时候，该函数自动被调用
        # 关闭线程
        self.video_task.finishTask()
        print("关闭视频采集任务，结束应用")

    def show_video(self,h,w,c,data):
        # 把字节流转换为QImage
        q_image = QImage(data,w,h,c*w,QImage.Format.Format_BGR888)
        # 把QImage转换为QPixMap
        q_pixmap = QPixmap.fromImage(q_image)
        # 显示
        self.ui.lblVideo.setPixmap(q_pixmap)
        self.ui.lblVideo.setScaledContents(True)

    def changeBackground(self,button):
        if button == self.ui.btnBack1:
            self.sig_backtype.emit(1)
        if button == self.ui.btnBack2:
            self.sig_backtype.emit(2)
        if button == self.ui.btnBack3:
            self.sig_backtype.emit(3)



