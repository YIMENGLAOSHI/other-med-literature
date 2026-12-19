# 应激颗粒的翻译图景（*Science Advances*，2025）
证据基础：全文（*Science Advances*，2025；DOI: 10.1126/sciadv.ady6859）

## 第三遍：数据留痕与文本规范

### 采集参数写得很细，这是加分项

倾斜序列的采集条件交代得相当完整：Titan Krios 配 K2 或 K3 相机、像素尺寸 1.37 Å、PACE-tomo 方案、±60° 至 −40° 的剂量对称倾斜、2° 步长、累计剂量约 110 e⁻/Å²、离焦 −2 至 −5 µm；重建用 IMOD/4.11.0 的加权背投影，分割用 MemBrainV2 加 Amira 人工修整，模板匹配用 STOPGAP，分类与精修用 RELION/3.1 与 M/1.0.9，最终分辨率 11、10、6.3 Å（40S、PIC、80S）。按冷冻电镜领域的惯例，这套描述足以让同行判断数据质量。

### 但原始数据没有去处

全文没有出现 EMDB 或 EMPIAR 登录号，也没有说明断层重建图、颗粒坐标、分类所用的掩膜是否公开。图注里反复出现的"Source numerical data are available in dataset S1/S2/S3"只覆盖绘图用的数值，不覆盖图像。对一篇以原位断层扫描为核心证据的论文，把重建图存入 EMDB、把 tilt series 存入 EMPIAR 是行业通行做法；缺这一步，读者无法独立检验"颗粒内外构象分布相似"这一核心判断，也无法复用坐标做二次分析。

### 三处图文不符需要澄清

除前文所述的 K-S 表述与 28S/18S 的取样范围外，还有一处：Fig. 3A 的环形图同时呈现"SG 内""胞质"与"未处理细胞的胞质"三组，图注只写了"within and outside SGs of HeLa cells treated with sodium arsenite"以及"cytosolic region of control cells without stress"，没有说明三组的颗粒数、tilt series 数与统计检验。读者无法从图注判断环图的比例是粒子数占比还是浓度占比——这两者在分母不同时并不等价。

### 单位、缩写与一致性

全文的浓度单位混用 µM 与"per tomogram volume"的换算结果，Methods 给的是 N/(N_A·V_tomo)，正文讨论时又直接称"concentration"，中间没有换算示例。缩写方面，PIC（预起始复合体）与 40S、60S、80S 并列使用尚清楚，但"small subunit–containing ribosomal components"与"40S/PIC"在同一段里交替出现，含义有细微差别（前者含 80S 中的 40S 部分）。图注中的 fig. S1 至 fig. S9 编号与正文引用基本一致，未发现错引。

### 声明部分

本文本中未见作者贡献、致谢与资助段落，也未见数据可得性声明；这在 Science 系列的正刊格式里通常单列，文本中缺失可能是抽取所致，也可能是原刊把这些内容放在文末而被截断。由于无法确认，相关事项一并列入"无法核实"。利益冲突声明同样未见。研究不涉及人类受试者与动物，伦理审批不适用。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML（SOURCE: fulltext，DOI: 10.1126/sciadv.ady6859），对应 *Science Advances* 的正式版本（含 Supplementary Materials 的 fig. S1–S9、movie S1–S2、dataset S1–S3 索引）。评审轮次、审稿人身份与意见无法从文本核实；该刊是否公开评审文件无法核实；是否曾以 bioRxiv 预印本形式发布、发表后有无勘误或撤稿，无法核实。文本未标注版本号，故本文批判针对首发版；补充材料本体未随文本提供，其中断层图与坐标是否公开亦无法核实。

DeepSeek
