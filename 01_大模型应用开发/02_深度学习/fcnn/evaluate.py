import torch
from torch.utils.data import DataLoader
from torch import nn
# 验证损失值，准确率
@torch.no_grad()
def evaluate_model(model,ds,loss_f) ->(float,float):
    loader = DataLoader(ds,batch_size=150,shuffle=False)
    for x,y in loader:
        # 推理
        y_=model(x)
        y_=nn.Softmax(dim=1)(y_)   # 在预测的时候概率转
        # 计算损失
        loss=loss_f(y_,y)
        # 统计正确率
        # 得到标签（找出概率最大的下标，就是分类）
        # y_pred=torch.argmax(y_,dim=1) # 多分类，根据单热编码的规则：概率最大的下标就是分类id
        y_prob,y_pred=torch.max(y_,dim=1)
        # print(zip(y_prob,y_pred))
        # 比较
        accu=(y_pred ==y).float().mean()  # 准确率
        
    return accu.cpu().item(),loss.cpu().item()

    

    