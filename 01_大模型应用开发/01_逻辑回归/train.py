from fc import FUllConnection
from ds import IrisDataset
from torch import nn
import torch
from train_one import train_one
from evaluate import evaluate_model
epochs=1000
model = FUllConnection(4,3)
ds = IrisDataset()
loss_f = nn.CrossEntropyLoss()
optimizer=torch.optim.Adam(model.parameters(),lr=0.0001)
for e in range(epochs):
    v_loss=train_one(model,ds,loss_f,optimizer)
    if e %10 == 0:
        val_accu,val_loss = evaluate_model(model,ds,loss_f)
        print(f"轮数：{e:04d}.训练损失值：{v_loss:.6f} 验证损失值:{val_loss:.6f},验证准确率：{val_accu:.2f}")
        