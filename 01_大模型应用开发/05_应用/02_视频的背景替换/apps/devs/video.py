"""
    负责视频采集任务（多任务）
"""

from PySide6.QtCore import QThread,Signal
import cv2
from apps.core import MeetingImage

class MeetingVideo(QThread):
    sig_video = Signal(int,int,int,bytes)   # 类型基本类型：小数 字符串 字节流（对象都需要序列化技术转为字节流）
    
    def __init__(self):
        super(MeetingVideo,self).__init__()
        self.isLive = True  # 1.定义逻辑变量
        # 视频设备 
        self.camera = cv2.VideoCapture(0,cv2.CAP_DSHOW)

        # 控制背景的图片
        self.background = 0 

    def run(self):  #线程规范
        # run结束，线程就结束，所以使用死循环，线程一直工作
        while self.isLive:  # 2.使用逻辑变量控制循环m
            # print("采集视频")
            status,frame = self.camera.read()
            if status:
                # pass # 处理视频帧(图像：numpy数组)
                if self.background ==1:
                    frame = MeetingImage.blur(frame)
        
                if self.background ==2:
                    frame = MeetingImage.conv(frame)
                if self.background ==3:
                    frame = MeetingImage.sobel(frame,dx=1,dy=1)

                self.sig_video.emit(*frame.shape,frame.tobytes())
            else:
                
                raise Exception("读取视频出错")  # 抛出异常
                break
            QThread.usleep(80_000)
    
    def finishTask(self): # 3.改变逻辑变量，让run结束
        self.isLive = False 
        # 等待run结束
        while self.isRunning(): # 等待run结束
            pass
        self.camera.release() # 线程结束释放摄像头

    def recvBackgroundType(self,type):
        self.background = type
