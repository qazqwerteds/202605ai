import torch
from torch import nn
class AlexNet(nn.Module):
    def __init__(self,num_classes):
        super(AlexNet,self).__init__()
        # 定义层
        # 第01层
        self.conv1 = nn.Conv2d(3,96,11,4,0)
        self.relu1 = nn.ReLU(inplace=True)
        self.pool1 = nn.MaxPool2d(3,2)
        # 第02层
        self.conv2 = nn.Conv2d(96,256,5,1,2)
        self.relu2 = nn.ReLU(inplace=True)
        self.pool2 = nn.MaxPool2d(3,2)
        # 第03层
        self.conv3 = nn.Conv2d(256,384,3,1,1)
        self.relu3 = nn.ReLU(inplace=True)
        # 第04层
        self.conv4 = nn.Conv2d(384,384,3,1,1)
        self.relu4 = nn.ReLU(inplace=True)
        # 第05层
        self.conv5 = nn.Conv2d(384,256,3,1,1)
        self.relu5 = nn.ReLU(inplace=True)
        self.pool5 = nn.MaxPool2d(3,2)

        ##############################################
        # 增加一个自适应池化运算（指定池化核，缩小）：指定需要缩小的大小，池化层自动计算核大小与步长
        self.adaptive_pool = nn.AdaptiveAvgPool2d((6, 6))  # 纠正模型设计误差，或者图像输入误差等情况下调整[特征图]大小
        # 提升模型对图像误差适应
        ##############################################
        # 第06层
        self.drop1 = nn.Dropout(p=0.5)
        self.fc1 = nn.Linear(6 *6 *256,4096)
        self.relu6 = nn.ReLU(inplace=True)
        
        # 第07层
        self.drop2 = nn.Dropout(p=0.5)
        self.fc2 = nn.Linear(4096,4096)
        self.relu7 = nn.ReLU(inplace=True)
        # 第08层
        self.fc3 = nn.Linear(4096,num_classes)

    def forward(self,x):
        x = self.conv1(x)
        x = self.relu1(x)
        x = self.pool1(x)

        x = self.conv2(x)
        x = self.relu2(x)
        x = self.pool2(x)

        x = self.conv3(x)
        x = self.relu3(x)

        x = self.conv4(x)
        x = self.relu4(x)

        x = self.conv5(x)
        x = self.relu5(x)
        x = self.pool5(x)

        # x = self.adaptive_pool(x)
        #=======================维度上的变化
        x = torch.flatten(x,1)  # 把x的第一维保持不变，后面从第二维拉伸成一维
        #=======================
        x = self.drop1(x)
        x = self.fc1(x)
        x = self.relu6(x)

        x = self.drop2(x)
        x = self.fc2(x)
        x = self.relu7(x)

        x = self.fc3(x)
        return x
    # 按照目录加载图像数据集，并且每个目录当成一个类别。
from torchvision.datasets import ImageFolder
# 加载过程中对图像进行预处理：图像增强（随机缩放裁剪：取局部；水平与垂直翻转）
from torchvision.transforms import Compose, ToTensor, Normalize, RandomResizedCrop, RandomVerticalFlip, RandomHorizontalFlip

transform = Compose([
    RandomResizedCrop((227, 227)),
    RandomHorizontalFlip(),
    RandomVerticalFlip(),
    ToTensor(),
    Normalize(mean=[0.56719673, 0.5293289, 0.48351972], std=[0.20874391, 0.21455203, 0.22451781]),  # 这些参数是来自ImageNet2012数据集的统计值
])

ds = ImageFolder(root=r"E:\aaaaqwq\code\01AI案例\datasets\imagenet", transform=transform)
from torchvision.datasets import ImageFolder
from torchvision.transforms import Compose, ToTensor, Normalize, RandomResizedCrop, RandomVerticalFlip, RandomHorizontalFlip
from torch.utils.data import DataLoader,random_split  # 切分数据集
def load_datasets(root:str,split_rate=0.8,batch_size=100):
    # 加载图像目录为数据集
    transform = Compose([
        RandomResizedCrop((227, 227)),
        RandomHorizontalFlip(),
        RandomVerticalFlip(),
        ToTensor(),
        Normalize(mean=[0.56719673, 0.5293289, 0.48351972], std=[0.20874391, 0.21455203, 0.22451781]),  # 这些参数是来自ImageNet2012数据集的统计值
    ])
    _ds = ImageFolder(root=root,transform=transform)
    # 切分为训练集和验证集
    ln = len(_ds) # 数据集的个数
    ln_train = int(ln*split_rate)  #训练集个数
    
    _ds_train,_ds_valid = random_split(_ds,[ln_train,ln-ln_train])  # 专门是对Dataset对象进行切分
    # 转换为批次数据集 
    _loader_train = DataLoader(_ds_train,batch_size=batch_size,shuffle = True)
    _loader_valid = DataLoader(_ds_valid,batch_size=batch_size,shuffle = False)

    return _loader_train,_loader_valid,ds.classes,ds.class_to_idx
import torch
from tqdm import tqdm
@torch.no_grad
def evaluate(model, loader: DataLoader, loss_f, device :str = "cuda") -> (float, float):
    model.eval()
    """
    评估模型的准确率与损失值
    Args：
        model：被评估的模型
        loader: 评估使用的数据集
        loss_f: 评估损失值的损失计算函数
    Return:
        返回数据集在模型上的准确率与损失值
    """
    all_loss = 0.0   # 累加每个批次的样本的损失
    all_corr = 0     # 累加每个批次的预测正确样本数量
    batch = 0
    num_sample = 0
    
    model.to(device)
    # tqdm是包装器，包装以后还是一个loader
    bar = tqdm(loader,leave=True,desc="评估中...",colour="green")  # 每次进度保留痕迹
    # for x, y in loader:
    for x, y in bar:
        x = x.to(device)
        y = y.to(device)
        # 1. 推理
        y_ = model(x)
        # 2. 计算损失值
        batch += 1
        all_loss += loss_f(y_, y).cpu().item()   # 累加的是这个批次的平均误差
        # 3. 计算准确
        num_sample += x.shape[0]
        y_pred = torch.argmax(y_, dim=1)
        all_corr += (y == y_pred).int().sum().cpu().item()    # half， float，int，long
        bar.set_postfix({
            "验证集损失值":  f"{all_loss/batch:.6f}",
            "验证集准确率":  f"{all_corr / num_sample *100:.2f}%"
        })
    return all_corr / num_sample, all_loss / batch
from tqdm import tqdm
def trainone(model, loader, loss_f, optimizer, device="cuda") -> list[float]:  # 返回的是小数数组（可视化）
    """
    训练一轮模型：
    Args：
        model：被训练的模型
        loader：训练数据集
        loss_f: 损失计算函数
        optimizer: 训练优化器
    Return：
        返回数据集的每个批次的损失值（通过损失值，比较优化器的优劣）
    """
    all_loss :list[float] = []
    model.to(device)
    process = tqdm(loader,leave=True,desc="训练中...",colour="red")
    for x, y in process:
        x = x.to(device)
        y = y.to(device)

        y_ = model(x)
        loss = loss_f(y_, y)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        all_loss.append(loss.detach().cpu().item()) 

        process.set_postfix({
            "训练集损失值": f"{sum(all_loss)/len(all_loss):.6f}"
        })
    return all_loss  # 全部是标量
# 1.超参数
epochs = 20
lr = 1e-4

# 2.模型
model = AlexNet(40)
# 3.数据集
loader_train,loader_valid,classes,classes2idx = load_datasets(r"E:\aaaaqwq\code\01AI案例\datasets\imagenet")
# 4.损失函数
loss_f = nn.CrossEntropyLoss()
# 5.优化器
optimizer = torch.optim.Adam(model.parameters(),lr=lr)
# device = "cuda" if torch.cuda.is_available() else "cpu"
interval = 1
print("开始训练")
model.to("cuda")
losses = []
for e in range(epochs):
    # 训练
    all_loss = trainone(model, loader_train, loss_f, optimizer)
    losses += all_loss  # 存储损失值（可视化）
    t_loss = sum(all_loss) / len(all_loss)  # 得到一轮的平均损失
    if e % interval == 0: # 隔interval轮，评估模型
        v_accu, v_loss = evaluate(model, loader_valid, loss_f)
        # 输出训练损失值，验证损失值，验证准确率
        # print(F"轮次：{e:04d} / {epochs}, 训练损失值：{t_loss:.4f}, \t验证损失值：{v_loss:.4f}，验证准确率：{v_accu*100: .2f}%")
        # 保存模型
        torch.save(model.state_dict(), "alexnet.pt")
print("结束训练")
import cv2
# 1. 图像的预处理（PreProcess）
filename = "images/fimg_1159.jpg"
# 读取图像（PIL， Opencv）：最终必须是PIl.Image
# img = Image.open(filename)
img = cv2.imread(filename, cv2.IMREAD_COLOR_RGB)
# 转换为PIL.Image
from PIL import Image
img = Image.fromarray(img)
# 转换为张量
from torchvision.transforms import Resize
transform = Compose(   # 分类图像不再对图像进行增强处理
    [
        Resize((227, 227)),          #RandomResizedCrop(227),
        # RandomHorizontalFlip(),
        # RandomVerticalFlip(),
        ToTensor(),
        Normalize(mean=[0.56719673, 0.5293289, 0.48351972], std=[0.20874391, 0.21455203, 0.22451781]),   # 均值与方差,(这个运算输入必须是Tensor图像，所以需要在ToTensor后)
    ]
)
img = transform(img)  # transform也遵循Module的规范
img = img.view(-1, 3, 227, 227).to("cuda")  # NCHW
# 2. 推理
y = model(img)   # FFN推理， BP训练（梯度更新）
# 3. 分类的后处理(PostProcess)
# y转为概率
y = nn.Softmax(dim=1)(y) # 转为排他概率
# 得到类别ID
prob, cls_id = torch.max(y, dim=1)
# 把类别还原目录，目录还原成标签名称
label = classes[cls_id] # 目录名，就是原始标签
print(F"分类结果：{label}, 概率：{prob.detach().cpu().item(): .2f}")
import json
# 标签还原成名称
file_rules = r"E:\aaaaqwq\code\01AI案例\datasets\garbage_classify_rule.json"
# 打开文件，读取，加载为json
with open(file_rules,"r",encoding="utf-8") as fd:  # file descriptor
    lines = fd.read()
    rules = json.loads(lines)
    # rules = json.loads(fd)
# 使用字典得到标签名
cls_name = rules[label]
print(f"分类名称:{cls_name}")
import matplotlib.pyplot as plt
plt.figure(figsize = (12,5))
plt.plot(losses,"r-")