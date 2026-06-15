import cv2
from ultralytics import YOLO
import numpy as np
class DetectionYOLO:

    def __init__(self,model_file,type="det"):  # det,seg,pose
        # 初始化模型 
        self.type = type
        # 加载模型
        self.model=YOLO(model_file)

    def detect(self,img):
        if self.type !="det":
            raise Exception("目标侦测的类型必须是det")
        
        # 推理
        result = self.model(img)
        # 处理数据
        names = result[0].names
        boxes = result[0].boxes

        # 处理目标
        if boxes and boxes.cls  is not None and boxes.cls.shape[0] >0:
            clsid = boxes.cls.cpu().numpy().astype(int)

            confs = boxes.conf.cpu().numpy()
            position = boxes.xyxy.cpu().numpy().astype(int)

            # 目标名
            obj_names = [names[c] for c in clsid]

            # 标注
            for cl,co,po in zip(obj_names,confs,position):
                cv2.rectangle(
                    img,
                    pt1=(po[0],po[1]),
                    pt2=(po[2],po[3]),
                    color=(0,255,255),
                    thickness=3
                )
                cv2.putText(
                    img,
                    text=f"{cl}-{co*100:.2f}%",
                    org=(po[0],po[1]-10),
                    fontFace=0,
                    fontScale=1,
                    color=(255,255,0),
                    thickness=1

                )
        return img
    def seg(self,front_img,back_img):
        if self.type != "seg":
            raise Exception("必须是seg类型")

        # 推理
        result = self.model(front_img)

        # 取数据
        names = result[0].names
        if result[0].boxes and result[0].boxes.cls is not None and result[0].boxes.cls.shape[0] >0: # 表示侦测到目标

            clses = result[0].boxes.cls.cpu().numpy().astype(int)
            confs = result[0].boxes.conf.cpu().numpy()
            segs = result[0].masks.data.cpu().numpy()  # 取出分割的目标
            
            for cl,co,se in  zip(clses,confs,segs):
                if cl ==0:
                    #######################################
                    # 过滤：只对person处理

                    # 抠图
                    se = se*255
                    se_img = np.stack([se,se,se],axis=2)
                    # 缩放
                    h,w,_ = front_img.shape
                    se_img = cv2.resize(se_img,(w,h ))
                    # 使用&位运算
                    new_front_img = se_img & front_img
                    ######################################
                    # 挖空
                    back_img = cv2.resize(back_img,(w,h ))
                    se_inver_img = 255 - se_img
                    new_back_img = se_inver_img & back_img

                    # 合并
                    img = new_front_img  + new_back_img
                    cv2.putText(img,f"Conf:{co*100:.2f}%",org=(100,50),color=(0,0,255),fontFace=0,fontScale=0.8,thickness=1)
                    front_img = img
        return front_img
    def pose(self,img):
        pass