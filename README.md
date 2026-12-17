# 算术张量几何中带噪局部间隙的最优恢复误差

[中文研究稿](paper/Gaps-ZH.pdf) · [English manuscript](paper/Gaps-EN.pdf) · [英汉逐页对照](paper/Gaps-Parallel.pdf) · [English overview](README.en.md) · [复算说明](verification/README.md)

**测量值有一点误差，反推出的奇异值会差多少？** 当几个奇异值接近重合时，一个多项式的系数仍可估得很准，逐个区分它的根却困难得多。

这个仓库给出 [Antoine-Auguste Le Blanc 在第 14.2 节提出的第 (2) 问](https://hexagonmath.org/pdf/2612.01557v1#page=33) 在固定采样、有界加性噪声模型下的一份候选解答。研究稿、两种语言的排版源码和可复算例子均在这里。文稿尚未经过外部同行评审或完整形式化验证。

## 从一个三阶例子开始

取秩 3、几何宽度 1，在两个固定采样点比较两组趋于重合的归一化奇异值。下表来自[第 8 节的实验数据](verification/examples.csv)，每一列都是两组数值之间的最大绝对差。

| 扰动参数 $h$ | 间隙差 | 单个尺度差 | 多项式系数差 |
|---:|---:|---:|---:|
| $2^{-6}$ | $1.98\times10^{-7}$ | $3.87\times10^{-3}$ | $8.89\times10^{-7}$ |
| $2^{-8}$ | $3.09\times10^{-9}$ | $9.67\times10^{-4}$ | $1.39\times10^{-8}$ |

把 $h$ 缩小到四分之一，间隙差和系数差约缩小到原来的 $1/64$，而尺度差只缩小到原来的 $1/4$。这说明为什么在秩为 3 的最坏情形下，恢复单个尺度会出现立方根量级的误差。

## 论文的三个结果

已知秩 $r\ge 2$、宽度 $w>0$ 和单个赋值处，固定 $r-1$ 个不同的正采样参数。每条读数的绝对误差至多为 $\varepsilon$。局部间隙不随共同缩放而改变，因此只恢复归一化后的尺度。

1. **复数处的最优误差阶。** 令 $x_i$ 为非零奇异值除以弗罗贝尼乌斯范数，满足 $\sum_i x_i^2=1$。逐项恢复排序后的 $x_i$ 或 $x_i^2$，最坏误差的最优阶为 $\Theta(\varepsilon^{1/r})$。恢复 $\prod_i(1-x_i^2z)$ 的系数或平方列表的香农熵，最优阶为 $\Theta(\varepsilon)$。任意正次幂的公式见定理 1。
2. **有限处的离散效应。** 除以最大尺度后，参数落在离散网格上。定理 2 把最优误差阶与区分网格上不同多重集所需的幂和联系起来。
3. **双误差谱成本。** 在 [OpenAI 平面双误差定理](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) 成立的前提下，定理 3 将归一化正对角张量的一种渐近谱成本表示为几何宽度乘以比特熵。这项成本也可以按线性误差恢复。

对显式幂和观测公式，前两个结果的证明可以独立阅读。它们在算术张量几何中的解释使用了 [阿代尔比较定理 A.1](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf)。结论采用绝对误差。尺度接近零时，对数尺度和倒数型零点没有一致趋零的误差界。

## 用两条读数恢复三个尺度

在仓库根目录运行以下命令。Python 3.11 或以上版本即可，数值程序只用标准库。

```bash
python -B verification/recover.py
python -B verification/check.py
```

第一个程序从两条舍入后的读数出发，给出三个互不相交的有理数区间。第二个程序在临时目录重建结果并核对两份日志及 30 行实验数据。有限实验用于排错，证明见论文第 3 至 7 节。

[复算与编译](verification/README.md) · [题源、已有工作及反驳检查](REVIEW.md) · [LaTeX 源码](src/article.tex)

## 研究状态

原问题的精确恢复定理见 [Hexagon 2612.01557v1](https://hexagonmath.org/2612.01557v1)。一份[已有的秩 3 研究记录](https://github.com/artuskg/serious-integers-public/blob/1f50193c13e028d1ffdae13cb7a00347b337d388/attacks/wave-23/astra63_w23_intake_0259z_nongithub.md)考虑随目标深度调整采样点的前缀识别。本稿固定采样点，考察恢复整个列表的误差。

数学推导、代码、写作和翻译使用了 OpenAI Codex。本文未向期刊投稿，不主张全球首创。欢迎提供具体反例、证明中的疑点或相关先行文献。
