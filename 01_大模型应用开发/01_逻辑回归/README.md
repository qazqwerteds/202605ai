# 1. 逻辑回归的原理
## 1.1. 基本思维模式
### （1）分类建模
- 预测模型
    - 前提条件：二分类
        - 分类的直觉：两线分开两类物体（简化，直线，任何曲线都可以使用多段线段无限接近表示）
        - 多维空间：
            - 直线：线性矩阵运算
    - 假设：
        - 所有物体可以使用直线分割 - 分类
    - 建立数学模型：
        - y=Wx+b(线性代数，向量，矩阵)

- 二分类建模：
    - 假设有AB两个类别的数据$x$
        - 说明：W_A 是A类的权重向量，b_A 是偏置，x 是输入特征，y_A 是无噪声的理想输出值
        - $y_A=W_Ax+b_A$(理想)
        - 说明：ε_A 是A类的测量误差/噪声项，服从某种分布（通常假设为正态分布），ŷ_A 是实际观测到的输出值
        - $\hat{y_A}=W_Ax+b_A +\epsilon_A$(真实测量值)
        - 说明：W_B、b_B、ε_B 分别对应B类的权重、偏置和噪声
        - $\hat{y_B}=W_Bx+b_B +\epsilon_B$
        - 分类：
            - $\hat{y_A} - \hat{y_B}$
                - `>0`:A类
                - `<=0`:B类

- 数学模型：
    - $y=Wx+b +\epsilon_A$
    - 说明：这里的 $W = W_A - W_B，b = b_A - b_B，ε = ε_A - ε_B$
        - `y>0`:A类
        - `y<=0`:B类
- 补充：
    - 模式识别
        - 使用算法人工抽取特征（模式pattern）
        - 手工特征很难保存（无参）
    - 机器学习（与模式识别一致）
        - 通过机器抽取特征（自动，机器学习）
            - 有参（保存/读取）
        - 统计学习（参数估计）
            - 有参（SVM）
        - 逻辑回归
            - 机器学习的核心规律+参数（机器学习）
            - 逻辑回归
        - 神经网络
    - 深度学习
        - 神经网络+逻辑回归

### （2）概率建模
- 为什么要取概率
- $y = \begin{cases}1, & \hat{y} > 0 \\ 0, & \hat{y} \le 0 \end{cases}$
- 我们把分类判别转换为0-1之间的数来判断：把二分法的方式转换为概率表达方式
    - 概率就是$y \in {[0,1]}$
- 把y压缩到0-1之间：
    - 首选正态分布
- 构建上面分类的概率模型 - **情况 A**：
    - 假设 $ \varepsilon \sim \mathcal{N}(0, 1) $（正态分布）
        - $P(y=1 \mid x) = P(y^* > 0 \mid x) = P(\varepsilon > -w^T x) = 1 - \Phi(-w^T x) = \Phi(w^T x)$
        - 其中 $ \Phi $ 是标准正态分布的 CDF。
            - $\boxed{\Phi(z) = \dfrac{1}{\sqrt{2\pi}} \int_{-\infty}^{z} e^{-\dfrac{t^2}{2}} \, dt}$
    - **结论**：
        - 得到 **Probit 回归**。
        - 缺点：正态分布的 CDF 没有闭式解，计算时需要查表或数值近似，效率低。
- - 概率公式难以计算（查表）
- 构建上面分类的概率模型 -**情况 B**：
    - 假设 $\varepsilon \sim \text{Logistic}(0,1)$（逻辑分布）, 逻辑分布的 CDF 为：
        - $F(z) = \dfrac{1}{1 + e^{-z}}$
        - $P(y=1 \mid x) = 1 - F(-w^T x) = 1 - \dfrac{1}{1 + e^{w^T x}} = \dfrac{1}{1 + e^{-w^T x}} = \sigma(w^T x)$
    - **结论**：
        - 得到 **逻辑回归**。
        - 优点：σ(z)（sigmoid 函数）有闭式解，计算简单，是二分类任务的首选模型。
- - 预测模型：
    - $y=\sigma(xW+b+\epsilon)$
- 数学问题转换：
    - 分类问题：找直线问题：$y=Wx+b$,线$W,b$(前提样本x，标签y)
    - $y_A=W_Ax+b_A +\epsilon_A$,$y_B=W_Bx+b_B +\epsilon_B$
    - $把y_A$与$y_B$的大小进行判断，转换为正负判定问题
    - 把正负问题判定转换为${0,1}$问题
    - 把${0,1}$问题转换为概率问题
        - $y=\sigma(xW+b)$
- 分类建模=线性建模+概率建模
- 人工智能模型具有数学不可解释性
### （3）误差模型
- 假设：
    - 分类：要么是A类，要么是B类
        - 二项分布（伯努利分布）
        - $p(y \mid x) = \hat{y}^y\cdot(1-\hat{y})^{1-y}$
            - $p(0|x)=1-\hat{y}$ （模型预测为 0 的概率）
            - $p(1|x)=\hat{y}$ （模型预测为 1 的概率）
- 多样本：
    - 每个样本的测量是无关的。（独立事件）
    - 所有样本同时发生：$p=\prod\limits_{i=1}^n p(y|x_i)$
- $p=\prod\limits_{i=1}^n\hat{y_i}^y\cdot(1-\hat{y_i})^{1-y}$
- 误差最小，概率最大。
    - 找w，b使得p概率最大
- p的概率是基于样本的描述
    - 似然概率，似然函数
- - 把似然函数的最大值问题转换为最小值问题
    - 取自然对数
    - 取反
    - 似然函数$\to$损失函数(Loss)$\to$目标函数(Target)
        - 从二分类触发思考，得到的损失函数：二分交叉熵函数(Binary Cross Entropy)
            - 多分类：
                - 不再使用sigmoid（使用softmax）
                - 不在使用二分交叉熵函数（交叉熵）
- - $\boxed{\mathcal{L} = -\ell = -\sum_{i=1}^{N} \left[ y_i \ln \hat{y}_i + (1 - y_i) \ln(1 - \hat{y}_i) \right]}$

|符号	|          含义          |
|:----:|:--------------------:|
|N	|         样本总数         |
|yi​| 	第 i 个样本的真实标签（0 或 1） |
|y^​i​	|  模型预测第 i 个样本为 1 的概率  |
|L	|   最终损失值（BCE Loss）    |
|ℓ	| 对数似然（最大化 ℓ 等价于最小化 L） |
- 绝大部分情况下
    -选择概率函数是softmax函数（互斥概率）
- 误差模型：
    - 把找w，b的问题转换为求损失函数的最小值问题
### （4）梯度下降
- 求极值的最佳方法：
    - 极值定理：取一阶导数的零点
    - 问题：
        - 计算机不能求导
        - 计算机没有推理能力（一阶导数）
- 计算机能搞定的极值计算方法：
    - 梯度下降
- - 梯度下降建模
    - 前提条件
        - 计算机无法推到函数的一阶导数，但是计算机能够求出函数上任意一点的导数（点在函数曲线上的切线）
    - 随机在曲线上面取一个点$x_0$
        - 判别这个点在极值点的左边还是右边：直接求$x_0$在曲线上的切线（切线的斜率就是一阶导数）
        - 在左边：$x_0$必须加上一个值，往极小值靠拢
        - 在右边：$x_0$必须减去一个值，往极小值靠拢
    - 得到$x_1$
        - 重复上面步骤，重复足够多的次数，有理由相信，最后的x是接近极小值
        - 问题放在逻辑回归：
            - 误差函数：没有误差就是0，在逻辑回归找的极小值一直是0
            - 重复步骤：x接近0（1e-10）
- 逻辑回归：
    - 找到x=(W,b)，使得误差接近0
- 梯度下降模型：
    - $x_{\rm{new}}=x_{\rm{old}}-\lambda\cdot x _\rm{grad}$
- 如果我的导数很小或者很大:
    - 系数是认为设置：$\lambda$的值大小决定x接近极小值的速度
    - $\lambda$取值建议e-3到e-5之间
## 1.2 知识点补充
- 使用torch的张量表示
    - 标量：值（数学特性）
    - 向量：值，方向（几何）
    - 张量：值，方向，变化（物理特性）
        - 力学：受力变化
            - 变化$\to$导数
                - 距离变化：速度（速度是距离的一阶导数）
                - 速度变化：加速度（加速度是距离的二阶导数）
                - 像素的变化：图像的一阶导数（图像特征：卷积运算：sobel算子，laplace算子）
# 2. 逻辑回归的实现
## 2.1. 原生实现
## 利用torch自动求导，其他全部原生实现
## 包含：数据集、模型、sigmoid、损失、训练、评估

### （1）使用的模块
```python
import torch
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
```
### （2）数据集（鸢尾花）
- 鸢尾花数据集：取前两个特征，做二分类（0 vs 非0）
```python
iris = load_iris()
X = iris.data[:, :2]  # 只取前两个特征，方便可视化
y = (iris.target == 0).astype(np.float32)  # 二分类：山鸢尾为1，其余为0

# 转换为 tensor
X = torch.tensor(X, dtype=torch.float32)
y = torch.tensor(y, dtype=torch.float32).view(-1, 1)  # [n,1] 形状

# 训练集测试集划分
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```
### （3）定义 w，b
```python
# 输入特征维度：2
input_dim = X_train.shape[1]

# 定义参数，开启自动求导
w = torch.randn(input_dim, 1, requires_grad=True)
b = torch.zeros(1, requires_grad=True)
```
### （4）线性运算
```python
def linear(X, w, b):
    """线性层：z = X @ w + b"""
    return torch.matmul(X, w) + b
```
### （5）sigmoid函数
```python
def sigmoid(z):
    """sigmoid激活函数，把值压缩到 (0,1) 之间，表示概率"""
    return 1 / (1 + torch.exp(-z))
```
### （6）二分交叉熵函数（目标函数，损失函数）
```python
def binary_cross_entropy(y_true, y_pred):
    """
    二分类交叉熵损失（负对数似然）
    公式：L = -sum( y*log(y_hat) + (1-y)*log(1-y_hat) )
    """
    # 防止 log(0) 报错
    y_pred = torch.clamp(y_pred, 1e-7, 1 - 1e-7)
    loss = -torch.sum(y_true * torch.log(y_pred) + (1 - y_true) * torch.log(1 - y_pred))
    return loss
```
### （7）训练
- 学习率说明：
- 越大：收敛速度越快，但是精度差，容易震荡
- 越小：速度越慢，精度好（误差接近0），但训练慢
```python
lr = 0.01
epochs = 500
loss_list = []

for epoch in range(epochs):
    # 前向传播
    z = linear(X_train, w, b)
    y_pred = sigmoid(z)
    loss = binary_cross_entropy(y_train, y_pred)
    
    # 记录损失
    loss_list.append(loss.item())
    
    # 反向传播（自动求导）
    loss.backward()
    
    # 手动更新参数（梯度下降）
    with torch.no_grad():
        w -= lr * w.grad
        b -= lr * b.grad
        
        # 梯度清零
        w.grad.zero_()
        b.grad.zero_()
    
    # 打印日志
    if (epoch + 1) % 50 == 0:
        print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}")
```
### （8）模型评估（测试集）
```python
with torch.no_grad():
    z_test = linear(X_test, w, b)
    y_pred_test = sigmoid(z_test)
    y_pred_class = (y_pred_test >= 0.5).float()  # 概率转类别
    acc = (y_pred_class == y_test).sum().item() / len(y_test)

print(f"\n测试集准确率: {acc:.4f}")
print(f"训练后的 w = {w.data.numpy()}")
print(f"训练后的 b = {b.item():.4f}")
```
### （9）绘制损失曲线
```python
plt.plot(loss_list)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training Loss")
plt.show()
```