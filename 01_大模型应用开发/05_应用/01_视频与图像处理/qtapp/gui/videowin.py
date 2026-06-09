from PySide6.QtWidgets import QDialog
from .videoui import Ui_Video
from qtapp.dev.videodev import VideoDev
from PySide6.QtGui import  QImage,QPixmap
# 1. 继承
class VideoWindow(QDialog):
    
    # 2. 构造器
    def __init__(self):
        super(VideoWindow, self).__init__()
        self.ui = Ui_Video()
        self.ui.setupUi(self)   # 把ui关联在当前窗体
        # 启动摄像头设备
        self.camera=VideoDev()
        self.camera.start() # 线程启动:start只能调用一次
        # 4. 把信号与槽关联起来
        self.camera.Sig_video.connect(self.show_image)
        # 4. 设置一些属性
        self.show()  # 显示窗体
    
    
    # 3. 交互：事件函数重载(信号函数与槽函数)
    def closeEvent(self, e): # 事件函数：当点击窗体的关闭按钮会发生
        self.camera.close() # 关闭线程
        print("优雅地关闭线程.")
    # 3. 定义接受信号的函数(slot槽函数)

    def show_image(self,h,w,c,data):
        print(f"接收数据:{h},{w},{c}")
        # 显示图像:把data转换为QImage，在把QImage转换为QPixmap
        q_img = QImage(data, w, h, w * c, QImage.Format.Format_RGB888) # 颜色
        q_pix=QPixmap.fromImage(q_img)
        self.ui.lbl_video.setPixmap(q_pix)
        self.ui.lbl_video.setScaledContents(True)