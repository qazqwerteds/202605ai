# 大模型

## 1. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92/README.md">逻辑回归</a>
### 1.1. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92/README.md#1-%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92%E7%9A%84%E5%8E%9F%E7%90%86">逻辑建模与原理</a>
    - 1.1. 基本思维模式
        - (1) 分类建模
        - (2) 概率建模
        - (3) 误差模型
        - (4) 梯度下降
    - 1.2. 知识点补充
### 1.2. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92/README.md#2-%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92%E7%9A%84%E5%AE%9E%E7%8E%B0">逻辑回归的原生实现（原生，pytorch函数）</a>
- 原生实现：利用torch自动求导，其他全部原生实现
    - (1) 使用的模块
    - (2) 数据集（鸢尾花）
    - (3) 定义 w，b
    - (4) 线性运算
    - (5) sigmoid函数
    - (6) 二分交叉熵函数（目标函数，损失函数）
    - (7) 训练
    - (8) 模型评估（测试集）
    - (9) 绘制损失曲线
### 1.3. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92/README.md#3-pytorch%E5%AE%9E%E7%8E%B0-module%E5%AE%9E%E7%8E%B0">逻辑回归的Module实现（优化器，模型保存，模型评估，GPU）</a>
- 使用pytorch实现-函数实现
    - （1）数据集
    - （2）定义可训练参数
    - （3）使用torch的线性运算替代定制的线性运算
    - （4）使用torch的sigmoid函数替代定制的sigmoid函数
    - （5）使用torch的binary_cross_entropy替代定制的binary_cros_entropy
    - （6）使用torch完成训练
- pytorch实现-module实现
    - （1）数据集
    - （2）批次数据集
    - （3）实现模型
    - （4）训练
### 1.4. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92/README.md#4-%E6%B7%B1%E5%BA%A6%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C"> 逻辑回归的应用示例</a>
- 多层神经元构成的深度神经网络
    - （1）构建一个四层FF的神经网络
    - （2）数据集
    - （3）训练网络
- 训练可视化
    - （1）误差与准确率可视化
    - （2）分类效果可视化
    - （3）训练数据分析
## 2. <a href="https://gitee.com/ba-iahui/ai202605/tree/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/02_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0">深度学习</a>
### 2.1. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/02_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0/README.md#1-%E5%85%A8%E8%BF%9E%E6%8E%A5%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E4%B8%8E%E5%A4%9A%E5%88%86%E7%B1%BB">多分类与神经网络</a>
- 全连接神经网络的多分类实现
    - （1）全连接网络模型的实现
    - （2）数据集
    - （4）验证实现
    - （3）训练
    - （5）多分类可视化
    - 一般神经网络的构造思路
    - （1）手写数字数据集（机器视觉）
    - （2）构造全连接网络
### 2.2. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/02_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0/README.md#2-%E5%8D%B7%E7%A7%AF%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C">卷积神经网络</a>
- 图像特征
    - （1）opencv图像的读写
    - （2）卷积运算
    - （3）torch的卷积运算与卷积层
- 卷积神经网络实现
    - （1）LeNet-5网络模型实现
    - （2）手写数据集（保存几张图片）
    - （3）评估模型
    - （4）训练模型
    - （5）执行训练
    - （6）推理模型
### 2.3. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/02_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0/03_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0%E6%A1%86%E6%9E%B6torch%E5%9F%BA%E7%A1%80.ipynb">深度学习框架torch基础</a>
- （1）张量的创建
- （2）张量属性
- （3）张量的访问与读写
- （4）张量的运算- 运算符
- （5）张量的操作函数
- （6）神经网络的基本运算与层
- （7）自动求导
- （8）附录

## 3. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/03_%E5%9B%BE%E5%83%8F%E4%B8%8E%E6%9C%BA%E5%99%A8%E8%A7%86%E8%A7%89/README.md">图像与机器视觉</a>
### 3.1. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/03_%E5%9B%BE%E5%83%8F%E4%B8%8E%E6%9C%BA%E5%99%A8%E8%A7%86%E8%A7%89/README.md#1-%E5%9B%BE%E5%83%8F%E5%9F%BA%E7%A1%80">图像基础</a>
- OpenCV中图像
    - （1）图像的内存表示-numpy的矩阵
    - （2）颜色空间
    - （3）像素的操作
- torch中的数据集加载的图像
    - （1）使用opencv读取torch保存的图像
### 3.2. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/03_%E5%9B%BE%E5%83%8F%E4%B8%8E%E6%9C%BA%E5%99%A8%E8%A7%86%E8%A7%89/README.md#2-alexnet%E7%BD%91%E7%BB%9C%E6%A8%A1%E5%9E%8B">AlexNet模型的理解与实现</a>
- AlexNet的模型理解
    - （1）AlexNet模型结构示意图
    - （2）AlexNet模型结构说明
- Alex网络的实现
    - （1）模型
    - （2）数据集
    - （3）验证实现
    - （4）训练实现
    - （5）训练运行
    - （6）推理实现
### 3.3. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/03_%E5%9B%BE%E5%83%8F%E4%B8%8E%E6%9C%BA%E5%99%A8%E8%A7%86%E8%A7%89/README.md#3-vgg%E7%BD%91%E7%BB%9C%E6%A8%A1%E5%9E%8B">VGG网络模型</a>
- VGG网络模型
    - VGG网络说明深度网络存在可能（理论）
    - ResNet说明深度神经网络可以无穷叠加
    - （1）网络结构示意图
    - （2）网络参数
- VGG的网络实现
    - （1）模型实现
    - （2）数据集
    - （3）模型评估
    - （4）模型训练
    - （5）模型执行
    - （6）误差可视化
    - （7）推理
    - （8）每层的特征图可视化
## 4. <a href="https://gitee.com/ba-iahui/ai202605/blob/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/05_%E5%BA%94%E7%94%A8/01_%E8%A7%86%E9%A2%91%E4%B8%8E%E5%9B%BE%E5%83%8F%E5%A4%84%E7%90%86/README.md">项目应用</a>
### 4.1. Qt编程模式
- 1. Qt应用编程
- 2. 编程模式
    - Qt应用有AQpplication负责系统的底层处理
    - 每个Qt应用，都需要有一个窗体
- 3. UI的设计与使用
    - pyside6-designer设计UI
    - 把设计的文件编译成py代码\
    - 调用ui
### 4.2. 视频与图像处理
- 1. 视频采集
    - 创建视频捕捉设备
    - 使用read读取视频帧(判别状态)
        - 正常：发送信号
        - 异常：转移异常(raise Exception("异常描述"))
    - 显示numpy图像到Qt的组件Qlabel
        - 把字节转为QImage
        - 把QImage转为QPixelMap
        - 显示在组件- 创建视频捕捉设备
- 2. 图像处理
    - 颜色空间转换cvtColor
    - 几个图形的绘制：圆，文本，矩形，椭圆，标记
    - 图像的滤波 (卷积特征，高斯模糊，sobel,Laplace算子)
    - 图像的几何变换(可续)
- 3. 目标分割
- 4. 语音处理
- 5. 语音识别