# M3 · Do three directions for green take the same path?

**三个「绿色」方向会走同一条回路吗？**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#M3) · Python 3.12 · Standard library · 标准库

一个神经元、一枚稀疏特征和一根旋转后的坐标轴，都能让模型更愿意回答绿色。把问题换成补全颜色代码，哪一个会帮忙，哪一个会添乱？

A neuron, a sparse feature and a rotated coordinate all increase the model’s preference for green. Which helps when the task changes to completing a color code?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO pair`。使用正负两个分差，分别计算相对零分差的交叉熵变化，按正负顺序返回一对数。 将 `todo("pair")` 替换为你的表达式。

Find `# TODO pair` in `lab.py`. Return the cross-entropy changes at positive and negative margins relative to zero, in that order. Replace `todo("pair")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪些写入平均损失相同，逐题偏好相反？

Which writes have equal mean loss and opposite preferences on individual cases?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
