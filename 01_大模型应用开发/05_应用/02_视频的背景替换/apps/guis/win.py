from PySide6.QtWidgets import QDialog
from PySide6.QtWidgets import QPushButton
from .meetingui import Ui_meeting
class MeetingDialog(QDialog):

    def __init__(self):
        super(MeetingDialog,self).__init__()
        # 可以完成初始化扩展
        self.ui = Ui_meeting()
        self.ui.setupUi(self)
        
        # 界面
        self.show()

    # 扩展槽函数，事件函数

