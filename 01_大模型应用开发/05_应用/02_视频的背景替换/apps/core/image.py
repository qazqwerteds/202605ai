import cv2
import numpy as np
class MeetingImage:
    # 封装图像(滤波)

    @staticmethod
    def blur(img):
        img = cv2.GaussianBlur(
            src=img,
            ksize=(21,21),  # 越大越模糊
            sigmaX=30,  #正态分布标准差，越大越模糊
            sigmaY=30,  

            )
        return img
    
    @staticmethod
    def conv(img):
        kernel = np.array([
            [1,0,-1],
            [1,0,-1],
            [1,0,-1]
        ])
        img = cv2.filter2D(src=img,ddepth=-1,kernel=kernel,delta=128)
        return img
    
    @staticmethod
    def sobel(img,dx=1,dy=1):
        img = cv2.Sobel(src=img,ddepth=-1,dx=dx,dy=dy,ksize=5,scale=1.0,delta=128)
        return img




