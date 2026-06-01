import sklearn.datasets
import torch    #张量，自动求导
data,target=sklearn.datasets.load_iris(return_X_y=True)
# 获取，解包unpack
# 返回的是numpy向量
# 转换为变量
x=torch.Tensor(data[50:150])
y=torch.Tensor(target[0:100]).float().view(100,1)
print(x.shape,y.shape)
w=torch.randn(1,4) # 1*4
b=torch.randn(1) # 偏置项
w.requires_grad=True
b.requires_grad=True
w,b
def linear(x,w,b):
    return  x @ w.T+b
def sigmod(z):
    return 1/(1+torch.exp(-z))
def binary_cross_entropy(y_pred,y_true):
    return -(y_true*torch.log(y_pred)+(1-y_true)*torch.log(1-y_pred)).mean()
# 预测结果
y_pred = linear(x, w, b)
y_pred = torch.sigmoid(y_pred)
# 给y_pred加1e-7的边界，避免0和1
y_pred = torch.clamp(y_pred, 1e-7, 1 - 1e-7)
loss = binary_cross_entropy(y_pred, y)
# 超参数
epochs=100000
learn_rate=0.001
for e in range(epochs):
    # 1.先预测
    y_=sigmod(linear(x,w,b)) #两步调用合并一步
    # 2.计算误差
    loss=binary_cross_entropy(y_,y)
    # 3.自动求导
    loss.backward()
    # 4.梯度更新 #根据导数，加减（防止自动求导跟踪下面的运行）
    with torch.no_grad(): # 在上下文的环境，所有运算不被自动求导跟踪
        w-=learn_rate*w.grad
        b-=learn_rate*b.grad
    # 5.梯度清零
    w.grad.zero_()
    b.grad.zero_()
    # 等一定次数以后，观察模型训练的效果，模型评估，损失值评估，精确度评估
    if e%1000==0:
        # 损失值评估
        # 精确度评估
        y_[y_>0.5] = 1
        y_[y_<=0.5] = 0
        num_correct=(y_==y).float().sum() #总的预测正确的个数
        print(f"轮数：{e:05d},损失值{loss.item ():.4f}.精确数量：{int(num_correct):3d},准确率:{num_correct/100:.2f}")