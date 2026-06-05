import torch
from torch.utils.data import DataLoader
import torch.nn as nn
# 参数类型仅仅是阅读方便，不影响代码的执行
def train_one(model, ds, loss_f, optimizer) -> float:
    loader = DataLoader(ds, batch_size=10, shuffle=True)
    v_loss = 0
    v_num = 0
    for x, y in loader:
        y_ = model(x)
        loss = loss_f(y_, y)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        with torch.no_grad():
            v_loss += loss.cpu().item()
            v_num  += x.shape[0]
    return v_loss / v_num   # 平均损失值
    