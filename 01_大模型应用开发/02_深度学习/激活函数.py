# import torch
# import matplotlib.pyplot as plt
# import torch.nn as nn
# plt.rcParams['font.sans-serif'] = ['SimHei']
# x = torch.linspace(-1,1,100)
# y = torch.torch.nn.functional.tanh(x)
# plt.figure(1) 
# plt.title("tanh函数")
# plt.scatter(x,y,c="red",linewidth=1)

# y1 = torch.nn.functional.softshrink(x, lambd=0.5) 
# plt.figure(2) 
# plt.scatter(x,y1,c="red",linewidth=1)

# y2 = torch.nn.functional.silu(x,inplace=False)
# plt.figure(3) 
# plt.scatter(x,y2,c="red",linewidth=1)

# y3 = torch.nn.functional.normalize(x,p=2.0, dim=0, eps=1e-12, out=None)
# plt.figure(4) 
# plt.scatter(x,y3,c="red",linewidth=1)

# y4 = torch.nn.functional.mish(x,inplace=None)
# plt.figure(5) 
# plt.scatter(x,y4,c="red",linewidth=1)

# y5 = torch.nn.functional.softplus(x, beta=1, threshold=20) 
# plt.figure(6) 
# plt.scatter(x,y5,c="red",linewidth=1)

# y6 = torch.nn.functional.gelu(x, approximate='none')
# plt.figure(7) 
# plt.scatter(x,y6,c="red",linewidth=1)

# y7 = torch.nn.functional.rrelu(x, lower=1. / 8, upper=1. / 3, training=False, inplace=False) 
# plt.figure(8) 
# plt.scatter(x,y7,c="red",linewidth=1)

# m = nn.SiLU(inplace=False)
# x1 = torch.randn(200)
# y0 = m(x1)
# plt.figure(9) 
# plt.scatter(x1,y0,c="red",linewidth=1)

# m1 = nn.Mish(inplace=False)
# x1 = torch.randn(200)
# y0 = m(x1)
# plt.figure(10) 

# plt.scatter(x1,y0,c="red",linewidth=1)

import torch
import matplotlib.pyplot as plt
import torch.nn as nn

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

x = torch.linspace(-1, 1, 100)
y_tanh = torch.tanh(x)  # 修正：去掉多余的 torch.nn.functional

# 创建 2x5 的网格（10个子图）
fig, axes = plt.subplots(2, 5, figsize=(15, 6))
fig.suptitle('激活函数可视化', fontsize=16)

# 计算各个激活函数
y1 = torch.nn.functional.softshrink(x, lambd=0.5)
y2 = torch.nn.functional.silu(x, inplace=False)
y3 = torch.nn.functional.normalize(x, p=2.0, dim=0, eps=1e-12, out=None)
y4 = torch.nn.functional.mish(x, inplace=None)
y5 = torch.nn.functional.softplus(x, beta=1, threshold=20)
y6 = torch.nn.functional.gelu(x, approximate='none')
y7 = torch.nn.functional.rrelu(x, lower=1./8, upper=1./3, training=False, inplace=False)

# 随机数据
x1 = torch.randn(200)
m = nn.SiLU(inplace=False)
y0_silu = m(x1)
m1 = nn.Mish(inplace=False)
y0_mish = m1(x1)

# 绘制各个子图
functions = [
    (y_tanh, "tanh函数"),
    (y1, "softshrink"),
    (y2, "silu"),
    (y3, "normalize"),
    (y4, "mish"),
    (y5, "softplus"),
    (y6, "gelu"),
    (y7, "rrelu"),
    (y0_silu, "SiLU (随机数据)"),
    (y0_mish, "Mish (随机数据)")
]

for idx, (y_data, title) in enumerate(functions):
    row = idx // 5
    col = idx % 5
    axes[row, col].scatter(x if idx < 8 else x1, y_data, c="red", s=1)
    axes[row, col].set_title(title)
    axes[row, col].grid(True, alpha=0.3)

plt.tight_layout()
plt.show()