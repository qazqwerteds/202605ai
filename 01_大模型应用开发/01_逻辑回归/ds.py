import torch
from torch.utils.data import Dataset, DataLoader
from sklearn.datasets import load_iris
#鸢尾花
class IrisDataset(Dataset):
    def __init__(self):
        super(IrisDataset, self).__init__()
        # 加载数据集
        _data, _target = load_iris(return_X_y=True)
        # 转成张量
        self._x = torch.tensor(_data, dtype=torch.float32)
        self._y = torch.tensor(_target, dtype=torch.long).view(-1)   # 多分类是long，

    def __getitem__(self, index):
        return self._x[index], self._y[index]

    def __len__(self):
        return self._y.shape[0] # 数据样本的数量