import torch
from torch import nn
import numpy as np
from matplotlib.colors import ListedColormap
from torch.utils.data import Dataset,DataLoader
from sklearn.datasets import load_iris
class FFN(nn.Module):
    """
    由三个逻辑回归构成的全连接神经网络（层可以堆叠，深度，[算力:数据集数量]）
    """
    def __init__(self):
        super(FFN,self).__init__()
        # 定义网络层
        self.fc1=nn.Linear(4,32) 
        self.sg1=nn.Sigmoid()
        
        self.fc2=nn.Linear(32,64) 
        self.sg2=nn.Sigmoid()
        
        self.fc3=nn.Linear(64,128)
        self.sg3=nn.Sigmoid()
        
        self.fc4=nn.Linear(128,64) 
        self.sg4=nn.Sigmoid()
        
        self.fc5=nn.Linear(64,16) 
        self.sg5=nn.Sigmoid()
        
        self.fc6=nn.Linear(16,8) 
        self.sg6=nn.Sigmoid()
        
        self.fc7=nn.Linear(8,1) 
        self.sg7=nn.Sigmoid()
        
    def forward(self,x):
        x=self.fc1(x)
        x=self.sg1(x)
        
        x=self.fc2(x)
        x=self.sg2(x)
        
        x=self.fc3(x)
        x=self.sg3(x)
        
        x=self.fc4(x)
        x=self.sg4(x)
        
        x=self.fc5(x)
        x=self.sg5(x)
        
        x=self.fc6(x)
        x=self.sg6(x)
        
        x=self.fc7(x)
        x=self.sg7(x)
        return x
    
#鸢尾花
class IrisDataset(Dataset):
    def __init__(self):
        super(IrisDataset,self).__init__()
        # 加载数据集
        _data,_target=load_iris(return_X_y=True)
        # 转成张量
        self._x=torch.tensor(_data[50:150],dtype=torch.float32)
        self._y=torch.tensor(_target[:100],dtype=torch.float32).view(-1,1)
        
    def __getitem__(self,index):
        return self._x[index],self._y[index]
    def __len__(self):
        return self._y.shape[0] # 数据样本是数量

device = "cuda" if torch.cuda.is_available() else "cpu"
@torch.no_grad #函数中的所有运算，不会被自动求导跟踪
def volid_model(model,loader):
    num_correct = 0
    num_sample = 0

    v_loss=0.0
    n_batch = 0
    model.to(device) #把模型移到GPU
    for x,y in loader:
        # 移动数据到GPU
        x=x.to(device)
        y=y.to(device)
        # 预测
        y_=model(x)
        v_loss+=nn.BCELoss()(y_,y)
        n_batch+= 1
        # 判定统计准确数量
        y_[y_>=0.5] = 1
        y_[y_< 0.5] = 0
        num_correct+=(y==y_).float().sum()  # 统计预测正确的样本
        num_sample+=y.shape[0]
    return num_correct / num_sample,v_loss / n_batch
model=FFN()
ds=IrisDataset()
loader=DataLoader(ds,batch_size=10,shuffle=False)
volid_model(model,loader)
# 训练
# 1. 模型
model = FFN()
# 2. 数据集
ds=IrisDataset()
loader=DataLoader(ds,batch_size=10,shuffle=True)
# 3. 损失函数
loss_f=nn.BCELoss()
# 4. 超参数
epochs=1000
lr=0.0001
# 5. 优化器
from torch.optim import Adam
optimizer=Adam(model.parameters(),lr=lr)

model.to(device)
for e in range(epochs):
    for x,y in loader :
        x = x.to(device)
        y = y.to(device)
        # 1. 推理
        y_=model(x)
        # 2. 计算损失
        loss=loss_f(y_,y)
        # 3. 自动求导
        loss.backward()
        # 4. 梯度更新
        optimizer.step()
        # 5. 梯度清零
        optimizer.zero_grad()
    # 模型评估
    if e %100 ==0:
        v_correct,v_loss=volid_model(model,loader)
        print(f"轮次:{e:05d}/{epochs},损失值:{v_loss.cpu().item():.4f}准确率:{v_correct*100:.2f}%")
        torch.save(model,"ffn.pt")
print("训练完毕")
    
def visual_classifiy(model,x,y,feature1,feature2,feature_name1,feature_name2,ax):


    x1_min,x1_max=x[:,feature1].min()-0.5, x[:,feature1].max()+0.5
    x2_min,x2_max=x[:,feature2].min()-0.5, x[:,feature2].max()+0.5
  
    xx1,xx2 = np.meshgrid(
        np.arange(x1_min,x1_max,0.02),
        np.arange(x2_min,x2_max,0.02)
    )
    ax.scatter(xx1,xx2)

    feature_means = x.mean(axis=0) 
  
    grid_points=np.zeros((xx1.ravel().shape[0],x.shape[1]) )# （所有网格的个数：4）

    grid_points[:,feature1] = xx1.ravel() # 网格点坐标
    grid_points[:,feature2] = xx2.ravel()

    for i in range(x.shape[1]):
        if i!=feature1 and i!=feature2:
            grid_points[:,i] = feature_means[i]
    with torch.no_grad():
        grid_tensor = torch.tensor(grid_points,dtype=torch.float32).to("cuda")
        model.to("cuda")
        y_pred = model(grid_tensor).detach().cpu().numpy()
        
        y_pred = (y_pred>=0.5).astype(int) 
        y_pred = y_pred.reshape(xx1.shape)
        
    ax.contourf(xx1,xx2,y_pred,alpha=0.3,cmap=ListedColormap(["#FFEEEE","#EEEEFF"]))
    # ax.scatter(xx1,xx2,y_pred,alpha=0.3,cmap=ListedColormap(["#FFFFFF","#0000FF"]))
    #根据样本标签，绘制样本点
    ax.scatter(x[:,feature1],x[:,feature2],c=y,cmap=ListedColormap(["red","green"]),s=10,edgecolors="yellow",linewidth=0.5)
    # 美化
    ax.set_xlabel(feature_name1)
    ax.set_ylabel(feature_name2)
    ax.set_title(F"({feature_name1}, {feature_name2})特征可视化")
"""
feature_pairs = [
    (0, 1, '花萼长度', '花萼宽度'),  # 花萼长度和宽度
    (2, 3, '花瓣长度', '花瓣宽度'),  # 花瓣长度和宽度
    (0, 2, '花萼长度', '花瓣长度'), # 花萼长度和花瓣长度
    (1, 3, '花萼宽度', '花瓣宽度')    # 花萼宽度和花瓣宽度
]
"""
ds=IrisDataset()       
loader=DataLoader(ds,batch_size=100,shuffle=True)
import matplotlib.pyplot as plt
plt.rcParams["font.family"]=["Microsoft Yahei"]
x = None
y = None
for _x, _y in loader:
    x = _x.numpy()
    y = _y.numpy()
    break

plt.figure(figsize=(3.2 * 2, 2.8 * 2))

ax1 = plt.subplot(221)
visual_classifiy(model, x, y, 0, 1, "花萼的长度", "花萼的宽度", ax1)

ax2 = plt.subplot(222)
visual_classifiy(model, x, y, 2, 3, "花瓣长度", "花瓣宽度", ax2)

ax3 = plt.subplot(223)
visual_classifiy(model, x, y, 0, 2, "花萼长度", "花瓣长度", ax3)

ax4 = plt.subplot(224)
visual_classifiy(model, x, y, 1, 3, "花萼宽度", "花瓣宽度", ax4)
plt.suptitle("=====分类可视化=====")  # 整个图标的标题

plt.tight_layout()
plt.show()
