# 05 两段式相关工作

按科学问题划分小节，每节默认严格两个自然段。保留原有分类、引用和对最近工作的具体介绍。不要重复引言的大背景或提前展开本稿全部公式。

**第一段写研究进展**。明确一个比较轴，如处理阶段、监督信号、坐标恢复对象、优化变量或评估目标。组织从基础方法到代表性近期工作，再到最接近的基线。用一两个具体技术差异解释不同路线的适用场景、代价和联系。近期性按领域和投稿时间判断，保留必要的开创性来源。核对原文而非根据方法名猜测，按论点就近引用。

**第二段写共同局限与本文切口**。先说明最强现有方案已解决的内容，再解释限制在何条件下出现、如何影响问题、本文选择干预哪个变量。末句引出本稿方法，避免笼统说“仍待进一步提高”或罗列自身优点。若当前文献没有支持某条批评，收窄为对具体设置的描述。

## 两段英文参考

以下虚构场景只示范组织。引用前核对实际发表内容，避免补造作者或年份。

> Approaches to incomplete sensor records differ in when they handle missingness. Imputation methods estimate missing readings before feature extraction. Mask-based classifiers instead use an indicator to identify which readings were observed. The two choices can coexist when a model receives both a filled sequence and its mask.

> A mask preserves the distinction between a missing reading and a measured zero. The averaging rule can still affect the summary presented to the classifier. If a window includes zeros inserted for missing readings, its mean depends on the number of inserted values. We therefore study the averaging rule and the observation mask as separate factors.

## 引文复核

建立短记录“待支持句｜文献题名和版本｜具体章节或页码｜支持程度｜现有引用键”。对新增事实优先检索原论文和正式出版记录，核对标题、作者、年份、DOI 和实际论断。排查误引二手来源、撤稿或更正、重复条目、未绑定键。缺可核实来源时标记缺口于稿外，禁止造键或把推荐文献写成已验证来源。
