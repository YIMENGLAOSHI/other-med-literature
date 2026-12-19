# 驱动蛋白 KIF13B 通过调控肝脏代谢防治代谢功能障碍相关脂肪性肝病（*Military Medical Research*，2025）
证据基础：全文（*Military Medical Research*，2025；DOI: 10.1186/s40779-025-00594-3）

## 第三遍：写作、报告规范与可复现性

### 动物伦理出现两个批号

Animals 一节连写两句："All experiments were allowed and followed the guidelines of the Institutional Animal Care and Use Committee of Peking University and were carried out under protocol (LA2021334)"，紧接着 "approved by the Laboratory Animal Ethics Committee of Peking University (LA2023460)"。Declarations 的 Ethical approval 只列 LA2023460。同一批动物实验出现两个编号，文中没有说明前者是课题批件、后者是设施许可，还是笔误。审稿与读者都会把这类不一致当作流程瑕疵；对一篇包含百余只小鼠与三十余只仓鼠的研究，批号与审批范围应当逐一对应到实验类型（敲除株制备、饮食干预、AAV 注射、动脉取材）。

### 自产测序数据没有登录号

Availability of data and materials 写了两句性质不同的话：公共数据集有编号（GSE126848、GSE212837、GSE225381），而 "The datasets generated and analyzed during the current study are available from the corresponding author upon reasonable request"。本文自产的肝脏 RNA-seq 是 Fig. 4a、4b 与 5784/1810 个差异基因的基础，也是"Kif13b 缺失上调 Srebp 通路、抑制 AMPK 通路"这一核心推断的出处，却没有存入公共库。"按需索取"在 2025 年已不被多数期刊视为合格的数据共享方式，因为读者无法核验差异基因列表、GSEA 的排序与阈值。至少应给出该 RNA-seq 的 GEO 编号与样本信息。

### 图注信息量大但 n 的归属不清

本文图注采用分段式（a 到 m 逐项说明），并嵌入了造模时长、剂量与统计方法，这在同类论文中属于较完整的一档。问题在于 n 的位置：Fig. 2 的图注在 f 项之后写 "n = 5"，在 l、m 项之后写 "n = 6"，读者无法判断 a 到 e 是否为 5、g 到 l 是否为 6；Fig. 1 覆盖公共数据集（GSE126848）、人肝染色（3 与 18）、小鼠芯片（4 与 6）与细胞实验，四套 n 混在同一段。Fig. 7 只在末尾给 "n = 5"，而该图含 Co-IP、质谱、蛋白结构分析与三组动物实验，五只显然只适用于最后一部分。图注越长，n 与面板的对应越需要逐项写明。

### 疾病命名与评分体系来自两套标准

全文用 MAFLD 与 MASH，评分却写 "MAFLD activity score: 0–8"，其分项（steatosis 0–3、lobular inflammation 0–3、ballooning 0–2）正是 Kleiner 等人为 NAFLD 建立的 NAFLD activity score，Methods 也照引 "a modified version of the system described by Kleiner et al."。同段又出现 "metabolic dysfunction-associated fatty liver (MAFL)" 这一在共识文件中并不常用的缩写。2023 年国际共识已改用 MASLD 与 MetALD，本文未讨论与旧命名的对应关系，读者在检索与引用时会遇到口径问题。评分体系沿用旧标准本身可以接受，但应明确说明"评分工具来自 NAFLD 体系、诊断框架用 MAFLD 标准"，否则跨研究比较会失准。

### 动物实验的报告要素缺项

按 ARRIVE 的清单逐项对照：样本量依据没有给（每组 5 至 8 只，为何是这些数字未说明）；随机化只写 "randomly assigned"，方法未写；组织学与免疫印迹的判读未设盲；剔除标准与人道终点未写（"observed daily"之外无描述）；饲养环境的温度、湿度、光照周期在 Methods 中只有 "specific pathogen-free standard facility"。相对做得好的部分是品系来源（Vital River、GemPharmatech）、饲料货号（D12492、D12108C、A02082002BR）、AAV8 剂量 2×10¹¹ vg 与慢病毒 1×10⁹ IU、以及 sgRNA 与基因型鉴定引物列于补充表。这些细节说明作者有能力写清楚，缺的是清单式核对。

### 人体部分缺一张基线表

24 例受试者（5 例对照、19 例 MAFLD）没有基线特征表：年龄、性别、BMI、腰围、空腹血糖、HbA1c、血脂、是否合并 2 型糖尿病、用药情况一概未列。免疫荧光只用了其中 3 例与 18 例，也未说明筛选规则。对一项把"患者肝内 KIF13B 降低"放在摘要首句的研究，基线表是判断混杂的第一道关口；缺它时，读者无法评估两组差异是否只是体重与血糖差异的伴随现象。取材科室、穿刺指征与标本冷缺血时间同样未写。

### 写作层面的重复与模板化

Discussion 第一段与 Conclusion 段几乎逐句重合（"Rodents with global or liver-specific knockout of the Kif13b gene exhibit spontaneous hepatic steatosis…"），摘要、Results 首段、Conclusions 三处也以相同句式复述同一组结论。每张图注末尾都重复 "KIF13B kinesin family member 13B"，正文每个缩写首次出现时也都展开一次，形成明显的模板痕迹。这类重复不改变事实，但会掩盖论证的层次：读者分不清哪一句是新推断、哪一句是复述。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Military Medical Research* 的在线发表版本，含 Background、Methods、Results、Discussion、Conclusions、Declarations（Ethical approval、Consent for publication、Competing interests）与 Availability of data and materials 各栏，另有 Author contributions 与 Funding（82270479、82070460、7242084、2021YFF0702802）。文本未见投稿、修回与接受日期，未见卷号与页码；年份依 DOI（s40779-025）推定为 2025 年。该刊是否公开评审报告、评审轮次与审稿人身份，本文本内没有相应栏目，无法核实；是否存在预印本、更正或撤稿，同样无法核实；期刊分区与影响因子不在文本内，无法核实。文本中 Supplementary Information 指向 Additional file 1，其内容（补充图 S1–S11、表 S1–S4）不在本批判可及范围内，相关细节无法核实。

DeepSeek
