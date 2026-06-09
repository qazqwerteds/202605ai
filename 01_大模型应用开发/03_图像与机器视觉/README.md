# 1. 图像基础
## 1.1. OpenCV中图像
### （1）图像的内存表示-numpy的矩阵
- opencv中图像的格式：
    - 由像素构成，每个像素使用BGR
        - 每个颜色分量：UINT8:U1\
    - 图像形状:[HWC]
### （2）颜色空间
- 不同的模块与框架采用不同的颜色空间：
    - 因为颜色使用的是三原色RGB（颜色的立体空间）
        - onpencv::BGR
        - matplotlib:RGB
        - Qt:RGB
    - 控制颜色空间：
        - 读取的时候：指定颜色空间：像素的格式：图像的格式
        - 使用颜色空间转换函数
### （3）像素的操作
## 1.2. torch中的数据集加载的图像
### （1）使用opencv读取torch保存的图像
- opencv,matplotlib的读取torch保存的图像
    - torch保存的图像是0-1的float32
    - opencv保存的是0-255的uint8