# 视频背景替换
## 1. QT的编程模式

- run.bat
    - main
        - MeetingQApplication
            - MeetingDialog
                - UI_Meeting(显示：视频，音频。输入：背景切换，音频的波特率)
                - MeetingVideo(视频采集)
                - MeetingAudio(音频采集)
        - MeetingImage
        - MeetingSagment
        - MeetingASR
### 1.1. 多任务
- 创建一个多线程任务
    - 继承QThread来实现一个多任务线程
    - Override(覆盖) run规范函数来实现任务代码
        - 为了任务持续执行。所有run中使用while循环不停工作
    - 创建线程对象，启动线程
    - 结束线程：(线程中提供了强制中断线程的方法 )
        - 定义一个逻辑变量
        - 在run的while使用逻辑变量，控制循环
        - 实现函数，改变逻辑变量(建议不要直接改变逻辑变量，而是使用函数改变)
        - 在需要结束线程的地方，调用线程结束函数
### 1.2. 交互
- 窗体的关闭事件(信号与槽)
    - closeEvent(e)
- 信号signal(模块直接数据交换的一种方法，强烈禁止使用函数调用来完成数据传递)
    - 定义信号 (信号的数据类型)
    - 发送信号

- 槽slot
    - 处理信号(slot函数)
    - 绑定slot函数与信号

- 收音机按钮的分组的交互
    - 预置的信号，信号发送：buttonClicked(button)
    - 使用信号：
        - 定义slot函数
        - 绑定信号与槽函数
## 2. 视频与图像处理

### 2.1. 视频采集

- 创建视频捕捉设备
- 使用read读取视频帧(判别状态)
    - 正常：发送信号
    - 异常：转移异常(raise Exception("异常描述"))
- 显示numpy图像到Qt的组件Qlabel
    - 把字节转为QImage
    - 把QImage转为QPixelMap
    - 显示在组件
### 2.2. 图像处理
- 颜色空间转换cvtColor
- 几个图形的绘制：圆，文本，矩形，椭圆，标记
```python
####################################################
# 矩形
# cv2.rectangle(frame,pt1=(100,100),pt2=(400,400),color=(255,0,255),thickness=5)
# cv2.rectangle(frame,rec=(120 ,120 ,200 ,200),color=(255,0,0),thickness=3)
# # 圆
# cv2.circle(frame,center=(200,200),radius=100,color=(255,0,0),thickness=1)
# # 椭圆
# cv2.ellipse(frame,center=(220,330),axes=(24,32),angle=45,startAngle=0,endAngle=360,color=(255,0,0),thickness=10)
# # 文本(opencv对中文不友好,可以解决)
# cv2.putText(
# #     frame,
#     text="Person",
#     org=(0,40),  # 文本的左下角和这个对齐
#     fontFace=0 , # 控制字体族
#     fontScale=1.0, # 控制字体大小
#     color=(255,0,0),
#     thickness=1
#     )
# cv2.arrowedLine(frame,pt1=(300,10),pt2=(300,310),color=(0,255,255),tipLength=0.05,thickness=3)
# cv2.drawMarker(frame,position=(350,350),color=(0,0,255),markerType=cv2.MARKER_CROSS,markerSize=10)
# 轮廓线
# 找到轮廓  
#  |- 转换为灰度
img_gray = cv2.cvtColor(frame,cv2.COLOR_RGB2GRAY)
#  |- 把灰度图像做二值化
_, img_binary=cv2.threshold(img_gray,127,255,cv2.THRESH_BINARY)
#  |- 找到图像的轮廓
contours,hierarchy=cv2.findContours(img_binary,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
# 绘制轮廓线
cv2.drawContours(frame,contours,-1,color=(0,0,255),thickness=1,maxLevel=0)

####################################################
```
- 图像的滤波 (卷积特征，高斯模糊，sobel,Laplace算子)
- 图像的几何变换(可续)
## 3. 目标分割


## 4. 语音处理


## 5. 语音识别




