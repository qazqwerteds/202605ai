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
- 利用torch自动求导，其他全部原生实现
- 包含：数据集、模型、sigmoid、损失、训练、评估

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
## 2.2.使用pytorch实现-函数实现
- 使用pytorch的所有封装
    - pytorch封装了张量，包含numpy中的所有运算（数组的操作，向量的运算，矩阵的运算）
    - pytorch实现了自动求导
    - pytorch实现了GPU的运算
    - pytorch实现了函数的封装
        - 损失函数
        - 高级的矩阵运算
        - 激活函数
    - pytorch实现可训练权重（参数：parameters）的管理
        - 提供计算框架的规范module
        - 提供运算叠加（搭建神经网络非常方便）
        - 提供权重更新的封装：优化器8
    - pytorch实现了数据集管理的工具
        - Dataset数据集规范
        - DataLoader批次数据集的规范
### （1）数据集
- python加载类，函数的时候：
    - 外部管理：
        - 设置PYTHONPATH环境
        - $PYTHON_HOME$/Lib/site-packages
        - 当前路径：
    - 内部管理：【.表示目录分离，目录与文件sklean/datasets/_base.py = sklearn.datasets._base.类，函数】
        - 包路径
        - 模块
        - 类与函数
```python
from sklearn.datasets import load_iris
import torch.nn.functional as functional
data,target=load_iris(return_X_y=True)
import torch
x = torch.tensor(data[50:150],dtype=torch.float32) #构建张量，指定元素类型
y = torch.tensor(target[0:100],dtype=torch.float32).view(100,1)
```
### （2）定义可训练参数
```python
w = torch.randn(1,4)
b = torch.randn(1)

w.requires_grad = True
b.requires_grad = True #可训练参数
```
### （3）使用torch的线性运算替代定制的线性运算
```python
from torch.nn import functional
y_=functional.linear(x,w,b)
y_.shape
```
### （4）使用torch的sigmoid函数替代定制的sigmoid函数
```python
z=torch.sigmoid(y_) #计算概率
z.shape
```
### （5）使用torch的binary_cross_entropy替代定制的binary_cros_entropy
```python
loss=functional.binary_cross_entropy(z,y,reduction="mean")
loss
```
### （6）使用torch完成训练
```python
epochs=10000
learning_rate=0.001

for e in range(epochs):
    # 1.推理+概率
    y_=functional.linear(x,w,b)
    y_=torch.sigmoid(y_)
    # 2.计算损失
    loss=functional.binary_cross_entropy(y_,y)
    # 3.自动求导
    loss.backward()
    with torch.no_grad():
        # 4.梯度更新
        w.data-=learning_rate*w.grad
        b.data-=learning_rate*b.grad
    # 5.梯度清零
    w.grad.zero_()
    b.grad.zero_()
    # 验证损失值。验证准确率
    if e % 100==0:
        print(f"轮数：{e:05d}/{epochs},损失值：{loss.detach().item()}",end="")
        # 克隆新变量，不再修改y_
        y_pred = y_.clone()
        y_pred[y_pred>0.5]=1
        y_pred[y_pred<=0.5]=0
        # 计算准确率
        corr_rate=(y_pred==y).float().mean()
        print(f",准确率：{corr_rate*100:.2f}%")
print("训练完毕")
```
## 2.3.pytorch实现-module实现
- torch.nn(层Layer)
    - 卷积层
    - 线性层
    - Transformer层
    - 池化层
    - 激活层
    - Dropout层
    - 损失层
- torch.optim
    - Adam
    - AdamW
- torch.utils.data:
    - 数据集Dataset
    - 批次数据集DataLoader
    ### （1）数据集
```python
import torch
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from torch.utils.data import Dataset, DataLoader
from torch import nn
from torch.optim import Adam #优化器
class IrisDataset(Dataset):
    """
        鸢尾花数据集实现
    """
    # 1.构造器
    def __init__(self):
        """构造器"""
        # 调用父类构造器
        super(IrisDataset,self).__init__()
        # 加载IRIS数据集
        data,target = load_iris(return_X_y=True)
        # 转换为张量
        self.x = torch.tensor(data[50:150],dtype=torch.float32) 
        self.y = torch.tensor(target[:100],dtype=torch.float32).view(-1,1)   # 自动推算是多大
    # 2.数据集的访问
    def __getitem__(self,idx): # 重载下标运算符
        """
            下标运算符
        Args:
            idx:数据下标
        Return：
            （样本，标签）
        Usage: 实例
        """
        return self.x[idx],self.y[idx]
    # 3.数据集的长度（可选）
    def __len__(self):  # 重载长度运算符
        """len运算符重载"""
        return self.x.shape[0]   # 数据个数
```
### （2）批次数据集
```python
loader = DataLoader(ds,batch_size=10,shuffle=True)
for x,y in loader:
    print(x,y)
    break
```
### （3）实现模型
```python
# 逻辑回归的预测模型
class LogistModel(nn.Module):
    """逻辑回归模型"""
    def __init__(self,in_features=4,out_features=1):
        super(LogistModel,self).__init__() #构造器的所有self成员变量，会自动成为可训练参数
        # linear自动定义w,b,而且定义的w，b默认就是requires_gtad=True
        self.fc=nn.Linear(   # 分类器
            in_features=in_features,
            out_features=out_features,
            bias=True
        ) #Layer
        self.sigmoid=nn.Sigmoid() #Layer
    def forward(self,x):
        y_=self.fc(x)   # 可调用对象 __call__==forward
        y_=self.sigmoid(y_)
        return y_
```
### （4）训练
- 1.批次数据集
- 2.损失函数
- 3.优化器
- 4.模型（推理）
- 5.评估
- 6.保存/加载
- 7.推理
```python
# 1. 数据集
ds=IrisDataset()
loader=DataLoader(ds,batch_size=20,shuffle=True)

# 2. 模型
model = LogistModel(4,1)
# 3. 损失函数
loss_f=nn.BCELoss() #相关函数对象（可调用对象）
# 4. 优化器
optimizer=Adam(params=model.parameters(),lr=0.0001)  # 指定需要训练的参数（可更新参数）
# 5. 超参数（轮数，学习率）
epochs=10000
# 6. 训练（推理，损失，自动求导，梯度更新，梯度清零，评估【可选】）
```
```python
#轮数
device = "cuda"
model.to(device) 
for e in range(epochs):
    # 批次数据集
    for x, y in  loader:
        x = x.to(device)
        y = y.to(device)
        # 1. 推理
        y_ = model(x)
        # 2. 计算损失
        # y = y.view(-1, 1)
        loss = loss_f(y_, y)
        # 3. 自动求导
        loss.backward()
        # 4. 梯度更新
        optimizer.step()   # 梯度更新
        # 5. 梯度清零
        optimizer.zero_grad()
            # 模型评估（损失，准确度）
    with torch.no_grad():
        y_[y_ >= 0.5] = 1
        y_[y_ <  0.5] = 0
        c_r = (y_ == y).float().mean()
        if e % 100 == 0:
            print(F"轮次：{e:05d}/{epochs}, 损失值：{loss.item():.4f}, 准确率：{c_r * 100:.2f}%")

print("====训练完毕====")
```