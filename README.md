<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>大模型 - 逻辑回归</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: "Microsoft YaHei", sans-serif;
        }

        body {
            background-color: #f8f9fa;
            padding: 30px;
            line-height: 1.7;
        }

        .container {
            max-width: 1000px;
            margin: 0 auto;
            background-color: #ffffff;
            padding: 35px 45px;
            border-radius: 12px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.06);
        }

        h1 {
            color: #2c3e50;
            font-size: 26px;
            margin-bottom: 25px;
            padding-bottom: 10px;
            border-bottom: 2px solid #3498db;
            display: inline-block;
        }

        h2 {
            color: #34495e;
            font-size: 20px;
            margin: 20px 0 12px;
        }

        a {
            color: #3498db;
            text-decoration: none;
            font-weight: 500;
        }

        a:hover {
            color: #2980b9;
            text-decoration: underline;
        }

        ul {
            list-style: none;
            margin-left: 20px;
        }

        li {
            color: #444;
            font-size: 15px;
            margin: 6px 0;
        }

        /* 层级缩进 */
        .level1 { margin-left: 0px; }
        .level2 { margin-left: 20px; }
        .level3 { margin-left: 40px; }
        .level4 { margin-left: 60px; }

        /* 标题栏背景 */
        .title-bg {
            display: inline-block;
            background-color: #e3f2fd;
            padding: 4px 12px;
            border-radius: 6px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>大模型</h1>

        <h2>
            1. <a href="https://gitee.com/ba-iahui/ai202605/tree/master/01_%E5%A4%A7%E6%A8%A1%E5%9E%8B%E5%BA%94%E7%94%A8%E5%BC%80%E5%8F%91/01_%E9%80%BB%E8%BE%91%E5%9B%9E%E5%BD%92" target="_blank">
                <span class="title-bg">逻辑回归</span>
            </a>
        </h2>

        <ul class="level1">
            <li>- 1. 逻辑建模与原理</li>
            <ul class="level2">
                <li>- 1.1. 基本思维模式</li>
                <ul class="level3">
                    <li>- (1) 分类建模</li>
                    <li>- (2) 概率建模</li>
                    <li>- (3) 误差模型</li>
                    <li>- (4) 梯度下降</li>
                </ul>
                <li>- 1.2. 知识点补充</li>
            </ul>

            <li>- 2. 逻辑回归的原生实现</li>
            <ul class="level2">
                <li>- 2.1. 原生实现：利用torch自动求导，其他全部原生实现</li>
                <ul class="level3">
                    <li>- (1) 使用的模块</li>
                    <li>- (2) 数据集（鸢尾花）</li>
                    <li>- (3) 定义 w，b</li>
                    <li>- (4) 线性运算</li>
                    <li>- (5) sigmoid函数</li>
                    <li>- (6) 二分交叉熵函数（目标函数，损失函数）</li>
                    <li>- (7) 训练</li>
                    <li>- (8) 模型评估（测试集）</li>
                    <li>- (9) 绘制损失曲线</li>
                </ul>
            </ul>

            <li>- 3. 逻辑回归的应用示例</li>
        </ul>
    </div>
</body>
</html>