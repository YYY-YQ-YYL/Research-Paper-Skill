# 调用手册 · Usage

[中文首页](../README.md) · [English](../README_EN.md) · [安装指南](installation.md)

## 从最少的材料开始

先给稿件、目标和可修改范围。目标期刊已确定时附上稿型和相关要求。只想检查一段时可以粘贴该段和对应数据。若希望核对版面，附上编译后的 PDF。涉及返修时附上编辑信和逐条意见，隐去不宜分享的信息。

| 目的 | 可以直接复制的指令 |
|---|---|
| 首次通读 | 用 $research-paper-skill 运行 01 和 02。先给期刊要求和贡献证据表，不改稿。 |
| 摘要与引言 | 用 $research-paper-skill 重写摘要和引言。保留引言分段与引用，只报告主结果，给出英文 LaTeX。 |
| 理论核查 | 用 $research-paper-skill 检查定理 2 的每一步，寻找反例，指出最小修正。 |
| 实验精修 | 用 $research-paper-skill 精简重复配置。每张图、每个表各写一段，保留顺序和标签。 |
| 格式检查 | 用 $research-paper-skill 检查栏数、跨页表格、留白与图注。只列问题和改法，不改图片。 |
| 投稿前审查 | 用 $research-paper-skill 区分阻断投稿的问题与可选增强。优先给无需重训的解决方法。 |
| 审稿回复 | 用 $research-paper-skill 对照审稿意见与修订稿。已完成项标明位置，未完成项不要写成已解决。 |

## 数值复核 · Arithmetic

在仓库根目录执行。工具只读取命令行数字，不打开论文、不连接网络。所有例子均为模拟数据。

```sh
python3 research-paper-skill/scripts/check_numbers.py diff 72 78 --unit percent
python3 research-paper-skill/scripts/check_numbers.py diff 0.72 0.78 --unit fraction
python3 research-paper-skill/scripts/check_numbers.py interaction 72 73 74 78 --unit percent
python3 research-paper-skill/scripts/check_numbers.py rate 50 --batch 2
```

- `diff` accepts scores before and after a change. Both commands above give 6 percentage points and an 8.33% relative increase. A zero baseline has no defined relative change.
- `interaction` takes four scores in the order baseline, A only, B only, both. The interaction is the change in A's effect when B is enabled. Here it is 3 points. It does not establish statistical significance.
- `rate` takes mean elapsed milliseconds for an entire batch. Two frames in 50 ms yield 40 FPS under serial processing. Keep measured throughput separate when latency and throughput use different timing protocols.
- `fraction` is for values from 0 to 1. `percent` is for values from 0 to 100. Avoid applying these units to quantities such as decibels.

## 结果如何核查

从修订稿任取一个定量结论，沿着“指标 → 对照 → 配置 → 原始位置”回查。若客户端不能访问期刊网站、编译环境或原始图件，应将相应项列为待核。任何生成文字在正式提交前都需要作者复核。
