from PySide6.QtCore import QThread,Signal
import cv2

class VideoDev(QThread):
    # 定义信号
    Sig_video=Signal(int,int,int,bytes)
    def __init__(self):
        super(VideoDev, self).__init__()
        # 定义摄像头设备
        # self.dev = cv2.VideoCapture(0)  # 摄像头驱动，0是摄像头的编号，从0开始编号
        self.dev = cv2.VideoCapture("shipin.mp4")
        self.isrun = True
    def run(self):
        """"
        线程的基本概念：
            1. 线程的要素： 代码 ，内存(共享) ,CPU(进程:代码,内存【独立】,CPU)
            2. 线程只能执行一次，结束后，必须重新创建
            3. 线程代码执行完毕，则线程结束
        """
        while self.isrun:
            # 循环抓取视频
            # 业务处理
            status,img=self.dev.read()
            if status:
                # 发送信号
                h,w,c=img.shape  # 解包
                self.Sig_video.emit(h,w,c,img.tobytes())
            else:
                print("设备故障")
                break
            # 建议线程需要暂停
            # QThread.sleep(1) # 单位是秒，类型必须是int
            # print("线程执行")
            QThread.usleep(100_000)  # 0.1秒（不独占CPU：释放CPU时间片给其他线程）
    def close(self):
        self.isrun = False
        # 等到线性程序结束
        while self.isRunning():
            pass  # 空语句