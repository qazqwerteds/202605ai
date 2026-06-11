import torch
import matplotlib.pyplot as plt
import torch.nn as nn
x = torch.linspace(-1,1,100)
y = torch.torch.nn.functional.tanh(x)
plt.figure(1) 
plt.scatter(x,y,c="red",linewidth=1)

y1 = torch.nn.functional.softshrink(x, lambd=0.5) 
plt.figure(2) 
plt.scatter(x,y1,c="red",linewidth=1)

y2 = torch.nn.functional.silu(x,inplace=False)
plt.figure(3) 
plt.scatter(x,y2,c="red",linewidth=1)

y3 = torch.nn.functional.normalize(x,p=2.0, dim=0, eps=1e-12, out=None)
plt.figure(4) 
plt.scatter(x,y3,c="red",linewidth=1)

y4 = torch.nn.functional.mish(x,inplace=None)
plt.figure(5) 
plt.scatter(x,y4,c="red",linewidth=1)

y5 = torch.nn.functional.softplus(x, beta=1, threshold=20) 
plt.figure(6) 
plt.scatter(x,y5,c="red",linewidth=1)

y6 = torch.nn.functional.gelu(x, approximate='none')
plt.figure(7) 
plt.scatter(x,y6,c="red",linewidth=1)

y7 = torch.nn.functional.rrelu(x, lower=1. / 8, upper=1. / 3, training=False, inplace=False) 
plt.figure(8) 
plt.scatter(x,y7,c="red",linewidth=1)

m = nn.SiLU(inplace=False)
x1 = torch.randn(200)
y0 = m(x1)
plt.figure(9) 
plt.scatter(x1,y0,c="red",linewidth=1)

m1 = nn.Mish(inplace=False)
x1 = torch.randn(200)
y0 = m(x1)
plt.figure(10) 
plt.scatter(x1,y0,c="red",linewidth=1)
