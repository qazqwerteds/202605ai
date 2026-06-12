from PySide6.QtWidgets import QApplication,QMainWindow
import sys
from apps.guis.win import MeetingDialog
class MeetingApplication(QApplication):

    def __init__(self):
        super(MeetingApplication,self).__init__(sys.argv)
        # 完成程序启动的时候初始化工作(扩展)
        self.win = MeetingDialog()

    # 成员函数的扩展工作


