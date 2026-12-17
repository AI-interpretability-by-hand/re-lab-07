# 07 · Steering tone with activation addition

**用激活向量调节语气**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#07) · Python 3.12 · Standard library · 标准库

「档案馆周五关门」和「敬请留意，档案馆周五闭馆」传达同一件事。假如模型把周五改成了周四，怎样让实验记录同时显示语气的变化和日期的错误？

“We’re closed Friday” and “Please note that the archive closes on Friday” convey the same fact. If a model changes Friday to Thursday, how can our experiment capture the gain in formality and the error in the date?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO avg`。将三个差向量逐坐标平均，之后才执行归一化。 将 `todo("avg")` 替换为你的表达式。

Find `# TODO avg` in `lab.py`. Average the three difference vectors coordinate by coordinate before normalization. Replace `todo("avg")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪种估计在增加强度时保持第二坐标？

Which estimate preserves the second coordinate as strength grows?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
