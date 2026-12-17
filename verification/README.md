# 复算与编译 · Reproduction and build guide

[中文介绍](../README.md) · [English overview](../README.en.md) · [Article](../paper/Gaps-EN.pdf)

## 数值检查 · Numerical checks

在仓库根目录运行，使用 Python 3.11 或以上版本，只需标准库。检查程序会在临时目录执行，两份日志与表格均保留原样。

Run from the repository root with Python 3.11 or later. The driver uses only the standard library. It runs the checks in a temporary directory, leaving the committed logs and data intact.

```bash
python -B verification/check.py
```

| Program / 程序 | Output / 结果 |
|---|---|
| [recover.py](recover.py) | [recovery.txt](recovery.txt) — rank-three interval inversion / 秩 3 区间反演 |
| [verify.py](verify.py) | [examples.csv](examples.csv), [run.txt](run.txt) — collisions, small entries, finite grids and integer scaling / 重合、趋零、有限网格和整数缩放 |

### 两条读数的反演 · Recovering three sizes

取秩 3、宽度 1、采样参数 1 和 4。读数为 0.05889152 与 0.11310009，各自误差至多为 $5\times10^{-9}$。令 $y_i=x_i^{2/3}$，$M_j=\sum_i y_i^j$。用下式将间隙转化为幂和。

For rank 3, width 1 and parameters 1 and 4, the readings are 0.05889152 and 0.11310009, each with error at most $5\times10^{-9}$. The power sums of $y_i=x_i^{2/3}$ satisfy

$$
M_1^3=9e^{-2g_1},\qquad M_2^3=3e^{-g_2},\qquad M_3=1.
$$

用交错级数夹住指数函数，通过牛顿恒等式计算系数区间，再找三个互不相交的区间，使所有符合系数界的三次式都在每个区间的两个端点异号。最后取 $x_i=\sqrt{y_i^3}$，向外舍入。

The script bounds exponentials by alternating sums, propagates rational bounds through Newton's identities, and finds three disjoint brackets with opposite endpoint signs for every polynomial in the coefficient box. It converts the brackets to $x_i=\sqrt{y_i^3}$ with outward rounding.

| Sorted size / 尺度 | Lower / 下界 | Upper / 上界 |
|---|---:|---:|
| $x_1$ | 0.3535528764 | 0.3535538732 |
| $x_2$ | 0.5443297620 | 0.5443323912 |
| $x_3$ | 0.7607249300 | 0.7607266010 |

程序在反演结束后才用 $y=(3,4,5)/6$ 检验输入相容性。这是特定样例的证书。若无法分离三个根，程序会报告失败。

The witness $y=(3,4,5)/6$ is used only after inversion to verify feasibility. This certificate covers the stated instance. The script reports failure if it cannot isolate three roots.

### 数据表 · Data table

`verify.py` 用 135 位和 180 位十进制精度分别计算 30 组样例，比较舍入后的结果。表中 $h=2^{-k}$，各差值列采用最大绝对误差。单独运行该程序会重写其同目录下的 `examples.csv`。

`verify.py` repeats 30 cases at 135 and 180 decimal digits and compares the rounded results. Each row uses $h=2^{-k}$ and maximum absolute differences. Running this program directly replaces `examples.csv` next to the script.

- `collision` — Section 5, near a triple collision, using coefficients of $F_2$ and entropy in nats / 三项趋于重合。
- `boundary` — Section 5, small entries, exponents $1/2,3/2$, coefficients of $F_1$ / 两个坐标接近零。
- `grid` — Section 8, grid ratio $1/2$, exponents 1 and 2, coefficients of $F_1$ / 有限处网格。

## 论文排版 · Building the manuscript

使用 TeX Live 2025 的 XeLaTeX、STIX Two、Fandol 和 xeCJK。中英文共用公式、编号和参考文献。每个版本编译两遍，再用 PyMuPDF 和 ReportLab 合版。

The source uses XeLaTeX, STIX Two, Fandol and xeCJK. Both editions share equations, labels and references. Compile each twice, then use PyMuPDF and ReportLab for the parallel edition.

```bash
python -m pip install -r src/requirements-parallel.txt
cd src
xelatex -no-shell-escape -halt-on-error Gaps-EN.tex
xelatex -no-shell-escape -halt-on-error Gaps-EN.tex
xelatex -no-shell-escape -halt-on-error Gaps-ZH.tex
xelatex -no-shell-escape -halt-on-error Gaps-ZH.tex
python parallel.py
```

编译产物保留在 `src/` 中。[paper/](../paper/) 存放已排版的稿件。 Rebuilt files stay in `src/`. The distributed PDFs are in [paper/](../paper/).
