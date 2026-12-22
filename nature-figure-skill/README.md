# 科研绘图 · Nature Figure Skill

把本目录整体复制到项目的 `.agents/skills/nature-figure-skill/`，在支持技能的客户端使用 `$nature-figure-skill`。可与论文写作技能独立使用。阅读 [绘图流程](SKILL.md) 和 [调用示例、PPT 色值与验收](production.md)。

**选择图型的依据是读者需要回答的问题。** 总览图交代结构，模块图解释技术细节，数据图检验效果。可以跨类借鉴布局，例如将总览图的四栏结构用在优化器模块中。

## 参考图册

按上传顺序编号。13 张 WebP 原文件，最后一张分上下两例，合计 14 个案例。点图放大。原图为用户提供的论文截图，保留可见图号与图注。原作者及来源信息以原文为准，未确认的题名和 DOI 不补写。第三方图片不随仓库代码授予 MIT 许可。用于比较绘图方法，发表或再分发前核实授权。

## 总览图

### 02　多尺度序列预测框架

四个虚线分区串起切分、嵌入、融合和输出。沿同一条彩色子序列追到预测端，能读懂特征如何重组。

**绘制建议**　给同源张量固定颜色，算子用短标签。只在关键融合点放方程，避免把每条连线都着色。

[![多尺度序列预测框架](assets/overview/02-segmentation.webp)](assets/overview/02-segmentation.webp)

### 07　多输入与阶段校准

输入共用上方分配线，三个阶段分别产生位置和尺度信息，编号将两处创新与对应运算关联。

**绘制建议**　先画依赖关系再定列宽。给加减项逐一找来源，预测中心与尺度分别接到相应输出。

[![多输入与阶段校准](assets/overview/07-calibration.webp)](assets/overview/07-calibration.webp)

### 13 下　基线与新方法并排比较

上下两行共享原图，采样网格和检测器在同列，新增偏移分支清晰可见。

**绘制建议**　对齐相同环节，为训练和推理加线型或文字编码。检查每条变换的真实方向。

[![基线与新方法并排比较](assets/module/13-coordinates.webp)](assets/module/13-coordinates.webp)

## 模块图

### 11　从骨干定位到算子展开

左列标插入位置，中列拆分与重复，右列解释多核、梯度分支和加权汇合。

**绘制建议**　从左向右渐增细节，最宽一栏留给创新。保留输入输出形状，分别画逐元素乘、求和与拼接。

[![从骨干定位到算子展开](assets/module/11-hierarchy.webp)](assets/module/11-hierarchy.webp)

### 13 上　双空间坐标变换

上排原图空间，下排放大空间，列方向区分真实照片、预测与标签。同色角点显示对应关系。

**绘制建议**　先标空间，再标箭头。检查图注与图内颜色所指是否一致，避免照搬可能互换的色义。查表和连续插值依实际实现标注。

[![双空间坐标变换](assets/module/13-coordinates.webp)](assets/module/13-coordinates.webp)

## 数据图

### 01　时间窗与分布变化

一幅横跨整行的序列定位区间，下排分别比较月份、窗口尺度和未来分布。

**绘制建议**　把窗口颜色带到密度图，注明带宽和归一化。把图例挪出峰值区。

[![时间窗与分布变化](assets/data/01-windows.webp)](assets/data/01-windows.webp)

### 03　四组预测与区间

同构小多图中，实线、虚线和嵌套区间同时表达观测、中心和不确定性。

**绘制建议**　宽区间先画。各序列单独标单位，统一图例，检查内外分位数顺序与时间对齐。

[![四组预测与区间](assets/data/03-intervals.webp)](assets/data/03-intervals.webp)

### 04　模型与预测步长的损失曲面

曲面给全局趋势，红点标观测，底部投影辅助定位。

**绘制建议**　模型名是离散类别，优先改成模型乘步长的热图。连续曲面只用于有插值依据的连续变量，比较时共享色标。

[![模型与预测步长的损失曲面](assets/data/04-surfaces.webp)](assets/data/04-surfaces.webp)

### 05　窗口敏感性

柱顶给精确值，连点显示先降后升。

**绘制建议**　按真实参数间距画点线，或明确横轴为类别。标出优化方向，单次最低点不代表稳定最优。

[![窗口敏感性](assets/data/05-sensitivity.webp)](assets/data/05-sensitivity.webp)

### 06　三种偏差诊断

哑铃图比较两组差距，折线显示跨步长演化，密度图比较分布移动。

**绘制建议**　三个面板各问一个问题。保留零线、分组条件和单位，倍数要能追溯到分母。

[![三种偏差诊断](assets/data/06-diagnostics.webp)](assets/data/06-diagnostics.webp)

### 08　点预测与概率热图

上排两条序列展示整体拟合，下排按市场情形并列概率矩阵，描边显示实际落点。

**绘制建议**　共享概率色标。核验每列概率总和及舍入误差，观察值描边单独解释，交代案例选择依据。

[![点预测与概率热图](assets/data/08-probabilities.webp)](assets/data/08-probabilities.webp)

### 09　同基线消融

分组内固定基础模型，跨数据源保持方法顺序，括线说明比较对象。

**绘制建议**　短差距改用点图或从零起柱。只标有检验支持的显著性，写清配对、样本量和相对变化分母。

[![同基线消融](assets/data/09-ablation.webp)](assets/data/09-ablation.webp)

### 10　机制验证与分量归因

左侧哑铃量化校准前后差距，右侧堆叠柱追踪各分量随步长的贡献。

**绘制建议**　先核验逐项相加能还原目标。负贡献用零线两侧分开，绝对贡献与带符号贡献分清。

[![机制验证与分量归因](assets/data/10-attribution.webp)](assets/data/10-attribution.webp)

### 12　混淆矩阵对照

同一类别顺序和蓝色色标让读者可追踪特定错分。

**绘制建议**　显式标注真值轴、预测轴、归一化分母与背景类。零、缺测和小值隐藏要区分，深色格用浅色数字。

[![混淆矩阵对照](assets/data/12-confusion.webp)](assets/data/12-confusion.webp)

## GitHub 方法对照

- [K-Dense · Scientific Visualization](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/scientific-visualization/SKILL.md) 强调数据来源、缺测、不确定性、色觉可读性和最终文件复核。这里将它们转成数据检查与缩印验收。
- [QIANJINYDX · Draw Science](https://github.com/QIANJINYDX/research-drawio-skill/blob/main/skills/draw-science/SKILL.md) 先明确科学问题、图的角色、拓扑和布线，再选择图元。这里用于总览与模块分工。
- [wuzenan44 · drawio](https://github.com/wuzenan44/drawio-skill/blob/main/drawio/SKILL.md) 强调按可编辑对象重建。这里分离真实照片、公式与标注，便于后续按圈选范围微调。

以上为设计思路来源。图册编号仅对应本目录内的参考图片，与这三个项目无隶属关系。
