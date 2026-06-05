import torch
from torch import nn

class FUllConnection(nn.Module):

    def __init__(self,in_features,num_classes=3):
        super(FUllConnection,self).__init__()
        # 处理参数
        self.in_features = in_features
        self.num_classes = num_classes
        # 定义层
        self.fc1=nn.Linear(self.in_features,16)
        self.ac1=nn.ReLU()
        self.fc2=nn.Linear(16,8)
        self.ac2=nn.ReLU()
        self.fc3=nn.Linear(8,self.num_classes)
        self.ac3=nn.Softmax(dim=1)  # sigmoid函数替换成排他概率

    
    
    def forward(self,x):
        x=self.ac1(self.fc1(x))
        x=self.ac2(self.fc2(x))
        x=self.ac3(self.fc3(x)) # 最后这个激活函数基本没啥用
        return x
print(dir())  # 打印所有可导出的名称