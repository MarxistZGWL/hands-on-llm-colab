# Hands-on Deep Learning, LLM & RL (with Google Colab)

一套从零开始、**新手友好、直觉优先、手推核心公式 + 手写基础代码**的现代深度学习、大模型与强化学习实战教程。

每份笔记本均做到**单文件自包含**，点击下方 **Open In Colab** 徽章即可在浏览器中零配置一键运行；也支持本地克隆后用 `uv` 一键还原环境。

## 快速开始

### 方式 1：浏览器一键运行（推荐新手）

直接点击下表各讲右侧的 **Open In Colab** 按钮即可打开运行，无需配置任何本地环境。

### 方式 2：本地运行（Apple Silicon Mac / Linux）

```bash
git clone https://github.com/MarxistZGWL/hands-on-llm-colab.git
cd hands-on-llm-colab
uv sync
```

在 VS Code 中打开任意 `.ipynb` 文件，右上角 **Select Kernel** 选择 `.venv` 即可在本地运行（支持 Apple Silicon `mps` 加速）；安装 Google 官方 `Google Colab` 插件后，也可以随时一键切到云端 GPU。

## 课程总览

| 章节 | 讲次与主题 | 核心内容 | 在线运行 |
| --- | --- | --- | --- |
| 第 0 章：环境配置 | [00_env_check.ipynb](ch00_setup/00_env_check.ipynb) | 本地 Mac MPS / Google Colab GPU 自动适配与矩阵乘法加速实测 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MarxistZGWL/hands-on-llm-colab/blob/main/ch00_setup/00_env_check.ipynb) |
| 第 1 章：地基与最小闭环 | [01_intro.ipynb](ch01_foundations/01_intro.ipynb) | 从租房故事建立机器学习核心认知：样本与标签、MSE、梯度下降与 15 行标准训练代码 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MarxistZGWL/hands-on-llm-colab/blob/main/ch01_foundations/01_intro.ipynb) |
| 第 1 章：地基与最小闭环（续） | 逻辑回归 / MLP 与反向传播 + 实战作业 | 交叉熵、L2 正则、纯 NumPy 手写两层 MLP 与 MNIST 分类 | 更新中 |
| 第 2 章：深度学习训练内功 | 第 3 讲 深层网络训练稳定性与优化 + 实战作业 | 梯度消失、Xavier/He 初始化、BatchNorm/LayerNorm、Adam/AdamW、Dropout | 更新中 |
| 第 3 章：经典架构演进 | 第 4 讲 CNN 与 ResNet / 第 5 讲 RNN / 第 6 讲 LSTM 与 GRU + 实战作业 | 卷积与残差连接、BPTT 与长程依赖、图像与文本实战对比 | 更新中 |
| 第 4 章：Attention 与大模型基础 | 第 7 讲 Attention / 第 8 讲 Transformer / 第 9 讲 BERT / 第 10 讲 GPT + 实战作业 | Q/K/V 与多头注意力、完整 Transformer Block、BERT 微调、从零训迷你 GPT 与 KV Cache | 更新中 |
| 第 5 章：强化学习与大模型对齐 | 第 11 讲 Q-Learning 与 DQN / 第 12 讲 策略梯度与 PPO / 第 13 讲 RLHF、DPO 与 GRPO + 实战作业 | MDP 与 Bellman 方程、手写 PPO 训通控制环境、小模型后训练偏好对齐 | 更新中 |
