# Research-Paper-Skill

**科研论文写作与投稿审查** · [English](README_EN.md) · [安装指南](docs/installation.md) · [示例稿](examples/manuscript.md) · [调用手册](docs/usage.md) · [MIT](LICENSE)

把论文中的每项贡献，追溯到对应的假设、推导和实验。你可以交给它一篇初稿，也可以只交一段难写的结果分析。它会按指定范围修改，并把需要作者核实的事实留在正文之外。

> **试一个模拟案例**
> 基线准确率为 72%，加组件 A 后为 73%，加 B 后为 74%，两者合用为 78%。论文应该写提高了 6 个百分点，还是 3 个百分点？
>
> **两个数字回答不同问题。** 联合方案比基线高 6 个百分点。A 在没有 B 时贡献 1 个百分点，在有 B 时贡献 4 个百分点。两者相差 3 个百分点，这才是交互量。
> [查看模拟数据、英文改写与审稿回复](examples/walkthrough.md)

## 快速开始

下载仓库并解压，复制 [research-paper-skill](research-paper-skill/) 整个目录到项目的 `.agents/skills/` 下。使用其他客户端时请看[安装指南](docs/installation.md)。所有核心指令和案例均可直接阅读，数值工具只使用 Python 标准库。

在支持技能的客户端选择 **Research-Paper-Skill**。例如在 Codex 中，附上初稿后输入下面任意一条。

**先判断论文是否讲得通**

```text
用 $research-paper-skill 通读全文。逐项列出研究问题、相对最近工作的增量、
理论成立条件和对应证据。先审不改，优先指出会改变结论的问题。
```

**只精修指定章节**

```text
用 $research-paper-skill 只改方法和实验，保留标签和图表顺序，压缩约八分之一。
每个关键公式单独编号，每张图表各用一段分析。不要新做实验，交付英文 LaTeX。
```

**完成全文投稿准备**

```text
用 $research-paper-skill 按目标期刊的研究论文要求优化全文。
先核对官方指南和最接近的工作，再逐章修订，最后给出可编辑稿和投稿前问题清单。
改图前先列明具体动作，等我同意。
```

## 12 个可组合模块

按名称或编号调用。局部修改只读取相关上下文，全文模式依次处理 01 至 11，有返修意见时同时使用 12。

| 阶段 | 模块 | 交付重点 |
|---|---|---|
| 定方向 | [01 目标期刊](research-paper-skill/references/01-journal.md) | 稿型、官方要求、出处、未核项 |
| 定主线 | [02 创新与证据](research-paper-skill/references/02-logic.md) | 最近工作、研究增量、可支持的结论 |
| 写作 | [03 摘要](research-paper-skill/references/03-abstract.md) | 用代表性结果回答研究问题，附英文参考 |
| 写作 | [04 引言](research-paper-skill/references/04-introduction.md) | 段落分工、贡献设置、英文参考 |
| 写作 | [05 相关工作](research-paper-skill/references/05-related.md) | 按技术路线比较，用第二段引出缺口 |
| 论证 | [06 方法与证明](research-paper-skill/references/06-method.md) | 变量定义、推导、成立条件和反例 |
| 论证 | [07 实验与讨论](research-paper-skill/references/07-experiments.md) | 公平对照、消融、归因、局限 |
| 写作 | [08 结论](research-paper-skill/references/08-conclusion.md) | 主要发现、适用边界、可验证的未来工作 |
| 校核 | [09 格式与图表](research-paper-skill/references/09-layout.md) | 栏数、留白、标注、图文对应、改图授权 |
| 校核 | [10 语言](research-paper-skill/references/10-language.md) | 精简长句、降低行内公式密度、统一术语 |
| 投稿 | [11 独立终审](research-paper-skill/references/11-review.md) | 必修问题、可选改进、补实验依据 |
| 返修 | [12 审稿回复](research-paper-skill/references/12-rebuttal.md) | 逐条意见、正文位置、修改证据与回复 |

## 适用范围

- 主要面向实验型论文，也提供理论稿和综述的适配原则。默认尊重原有结构、冻结章节与作者指定的交付形式。
- 可以使用 LaTeX、Word、PDF 或粘贴文本。读取文档、检查图像、检索最新规范、编译及渲染取决于运行环境。未实际完成的检查会列为待核。
- 可直接审阅图表和提出建议。改动图片、图内文字或曲线前需要作者同意。人工辅助框、原始预测和真实标注分开解释。
- 仓库中的研究案例与数据均为虚构教学材料。请勿把未公开论文、评审信、原始数据或身份信息提交到公开 Issue。作者负责核实事实和最终投稿。

## 可复算的数值检查

在仓库根目录运行以下命令。第一条输出联合增益和两因素交互量，第二条区分百分点和相对变化，第三条根据整批延迟估算串行吞吐。

```bash
python3 research-paper-skill/scripts/check_numbers.py interaction 72 73 74 78 --unit percent
python3 research-paper-skill/scripts/check_numbers.py diff 0.72 0.78 --unit fraction
python3 research-paper-skill/scripts/check_numbers.py rate 25 --batch 1
```

[工具用法和限制](docs/usage.md) · [贡献指南](CONTRIBUTING.md) · [更新记录](CHANGELOG.md) · [技能入口](research-paper-skill/SKILL.md)
