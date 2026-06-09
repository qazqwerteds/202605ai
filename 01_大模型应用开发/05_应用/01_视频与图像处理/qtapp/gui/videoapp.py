from PySide6.QtWidgets import QApplication
from qtapp.gui.videowin import VideoWindow

class VideoApp(QApplication):
    
    def __init__(self):
        super(VideoApp, self).__init__([])  # 需要列表
        # 每个Qt应用必须有一个窗体
        self.win = VideoWindow()