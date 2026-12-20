# Worked example · 从审查到改写

[Draft](manuscript.md) · [Usage](../docs/usage.md) · [Home](../README.md)

本例只用虚构数据，演示如何收窄理论主张、修正数值和回答审稿人。以下是参考输出，实际表述可以不同。

## 1. 先检查证据

| 初稿主张 | 可复核事实 | 建议 |
|---|---|---|
| 联合准确率提高 3 个百分点 | 78 减 72 为 6 | 3 是两因素交互量，分别报告 |
| 添加缺测位置时预测不变 | 保持不变的是非空窗口中观测值的均值 | 将证明限定在聚合量，明确追加时不删除有效值 |
| 预防设备故障 | 仅测量模拟分类准确率 | 删除部署效果主张 |
| 完全中断也能处理 | 测试窗口均至少包含一条有效读数 | 报告适用范围，说明空窗口问题 |

## 2. 替换英文摘要

> Zero filling can reduce a window average when sensor readings are missing. We examine two ways to represent missingness in a fault classifier. A binary mask identifies observed readings, and a separate aggregation rule computes their mean. Appending missing entries preserves this mean whenever the window contains at least one observation. On simulated test windows, the combined configuration achieved 78% accuracy, compared with 72% for the baseline. The effect of providing a mask depended on the averaging rule.

## 3. 一张表用一段解释

> Table 1 shows that adding the mask raised accuracy from 72% to 73% with zero filling and from 74% to 78% with the observed mean. The three-point difference between these gains describes the interaction in this run. Combining the two changes improved accuracy by six percentage points over the baseline.

## 4. 返修回复

假设上述修改已合入，并已在方法中说明有效窗口条件，可写如下回复。

> Thank you for asking us to separate the two effects. We revised the discussion of Table 1 to report the gain from adding the mask under each averaging rule. We also clarified in Methods that every evaluated window contained at least one reading. The observed mean is undefined during a complete outage, which falls outside the evaluated conditions.

正式回复中须以修订稿和实际记录为准，标明相应章节与页码。
