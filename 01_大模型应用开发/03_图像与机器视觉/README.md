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
# 2. AlexNet网络模型
## 2.1. AlexNet模型理解
### （1）AlexNet模型结构示意图
- ![98dc70f047cf1c4ea4d37b9533d9523e.jpg](attachment:cb9b10f3-8bfb-4a70-b9b5-8576b5fb9355.jpg)
### （2）AlexNet模型结构说明
- 卷积核的运算对图像大小的影响
    - $\boxed{\rm{输出大小} = \dfrac{\rm{输入大小} - \rm{核大小} + 2 \times \rm{补边大小}}{\rm{步长}} + 1}$

## 2.2. AlexNet的实现
### （1）模型
- 从今以后：
    - 如果模型中使用了Dropout，BatchNorm，LayerNorm，...
    - 模型分成两种模式：
        - 训练模式：model.train()
            - Dropout有效
        - 评估推理模式:model.eval()
            - Dropout无效
### （2）数据集
- 数据集的使用难度提升：
    - 最简单：鸢尾花：4长度向量，直接使用（转换为张量）
    - 最简单书写数字数据集，下载，转换为张量/自动的归一化
    - 普通：分类
        - 按照目录存放，每个目录一个类别
### （3）验证实现
### （4）训练实现
### （5）训练运行
# 3. VGG网络模型
## 3.1. VGG网络模型
- VGG网络说明深度网络存在可能（理论）
- ResNet说明深度神经网络可以无穷叠加
### （1）网络结构示意图
- c:\Users\lenovo\Documents\xwechat_files\wxid_mkiw25llh78822_3d12\temp\RWTemp\2026-06\791feda4e00d67709639b4e387f7b3ca\fa92cf5e2924cacdec3b44e4be8d27d6.jpg
### （2）网络参数
- c:\Users\lenovo\Documents\xwechat_files\wxid_mkiw25llh78822_3d12\temp\RWTemp\2026-06\791feda4e00d67709639b4e387f7b3ca\41fa200b3dd81085c574593e9d90f0ec.png
## 3.2. VGG的网络实现
### （1）模型实现
### （2）数据集
### （3）模型评估
### （4）模型训练
### （5）模型执行
### （6）误差可视化
### （7）推理
### （8）每层的特征图可视化