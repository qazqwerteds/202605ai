from PySide6.QtWidgets import QDialog
from .videoui import Ui_Video

# 1. 继承
class VideoWindow(QDialog):
    
    # 2. 构造器
    def __init__(self):
        super(VideoWindow, self).__init__()
        self.ui = Ui_Video()
        self.ui.setupUi(self)   # 把ui关联在当前窗体
        # 4. 设置一些属性
        self.show()  # 显示窗体
    
    # 3. 交互：事件函数重载(信号函数与槽函数)
    