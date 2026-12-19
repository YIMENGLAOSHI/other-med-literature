# 人类骨骼肌衰老图谱（*Nature aging*，2024）
证据基础：全文（*Nature aging*，2024；DOI: 10.1038/s43587-024-00613-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 统计单位是 10x 文库，不是供体

`## Statistics and reproducibility` 一节写得很坦白："our dataset contains two technical replicates (that is, 10x libraries) for a substantial number of the single-cell and single-nucleus donor libraries as well as one additional biological replicate for two donors' single-nucleus libraries ... it is not currently possible to construct a model that hierarchically decomposes donor effect into the effect of samples and also models additional covariates. Hence, we chose to use the 10x library as an individual replicate for the model fitting process. We acknowledge that this can artificially increase the significance for some of the results"。这段话把问题交代得比大多数论文清楚，但问题本身并没有被解决：全文的核心显著性判定是 LTSR > 0.9（"We used LTSR > 0.9 as a cutoff to call significant age effect on cell type compositions"），而 LTSR 是在"文库为重复"的模型下算出的。17 位供体若各自产生 2 个文库，样本单元就从 17 变成 30 余个，年龄效应的置信区间随之收窄，LTSR 随之升高。作者用 Extended Data 里的原始比例图作补救（"we also provide plots illustrating the raw cell type proportion data"），但原始比例图只能让读者自己用眼睛判断，"显著/不显著"的判定仍建立在被放大的自由度上。

### 设计是两块抽样，模型却把年龄当连续变量

以 `## Single-cell and single-nucleus skeletal muscle aging atlas` 为题的那一节写 "8 young (approximately 20–40 years old) and 9 aged (approximately 60–75 years old) donors"，两组之间隔着约 20 年的空档；而 `## Aging cell type composition analysis` 里的模型写 "Age denotes age in years, scaled and centered"，把年龄当作连续自变量拟合斜率，Milo 的邻域分析同样报告"随年龄变化的 log2FC"。在一段没有任何观测的区间上拟合线性趋势，得到的斜率对两端点的具体构成极为敏感：把一位 20 岁换成 25 岁、把一位 60 岁换成 75 岁，斜率都会变，"随年龄单调变化"的叙述也就失去依据。更矛盾的是，讨论里写 "we included a few specimens from middle-aged donors (approximately 50–60 years old)"，与结果开篇的"8 + 9"两段式描述不一致——若真有 50–60 岁的供体，他们被算进了哪一组、有没有进入模型，正文没有交代。

### 事后剔除供体，剔除理由与结局相关

`## Statistics and reproducibility` 一节列了三处剔除：rare or donor-biased cell types 从 Fig. 1d 排除；"donor 343B was considered an outlier for myonuclei analyses in Fig. 3e due to demonstrating abnormally high abundance of II-OTU population"；"donors 502B, 582C and 583B were excluded from analysis in Fig. 4c due to the fact that more than 75% of myonuclei in those donors could not be confidently assigned to a particular subtype"。第三处尤其需要注意：分型失败率超过 75% 意味着这位供体的肌核数据几乎不可用，而"分型失败"本身可能与年龄、组织质量、缺血时间相关。在总共 17 位供体的前提下，单个图剔除 3 位（约 18%），且剔除依据是"结果好不好分型"，这就不是预先设定的排除标准，而是事后按结果修剪样本。图 4 是本文关于"快肌纤维丢失被代偿"的关键证据，其可信度直接受这一剔除影响。

### 分型阈值 0.5 是任意设定，且未做敏感性分析

`## Single-cell data pre-processing and integration` 之一节写 "Myonuclei typing was performed using single-nucleus expression measurements of MYH1, MYH2 and MYH7, which were scaled by library size and log transformed; a minimum threshold of 0.5 was used to classify myonuclei as expressing a particular gene."。用单一阈值把连续表达切成"纯 I / 纯 IIA / 纯 IIX / 四种 hybrid / unclassified"，切点选 0.5 没有任何依据陈述；而"unclassified"的比例在某些供体超过 75%（见上），说明这个切点把大量肌核丢进了灰区。本文最重要的两个结论——"slow-to-fast myonuclei shift"与"MYH8+ 肌细胞代偿"——都依赖这套分型。阈值改成 0.3 或 0.8，hybrid 与 unclassified 的比例会显著变化，"转移"的方向能否保持，正文没有给出任何敏感性分析。

### 验证实验的样本量与人群

验证部分的动物与组织规格是：小鼠 "Three 19-month-old and five 3-month-old male mice of the C57BL/6JRj strain"，只有雄性、只有两个年龄、每组 3 与 5 只；RareCyte 多重免疫荧光 "two young versus two aged donors"；qPCR "three biological repeats per group"；FACS 分选后的 qPCR "three donors for both panels"、"three young versus three or four aged donors"。把这些数字放在一起看，本文的"验证"多为 n = 2 至 4 的组间比较，且 Fig. 2d 的核心比较写 "young (five donors) versus aged (seven donors)"，与图谱的 8 与 9 位供体又不同——剔除发生在哪一步、剔了几位，正文未说明。更要注意人群拼接：图谱用的是英国器官捐献者的肋间肌，而肌纤维分型的免疫荧光"fresh-frozen blocks of muscle biopsies (obtained from Chinese patients)"来自中山大学孙逸仙纪念医院胸外科手术患者。两个队列的年龄分布、合并症、取材时间与组织处理都不同，用后者去"验证"前者的肌纤维比例，跨的是两套人群而不只是一次技术重复。

### 细胞通讯分析只查了四条配体

`## Cell–cell communication analysis` 一节写 "We used the CellPhoneDB algorithm (version 3) and database to obtain the list of all possible cell type pairs and receptors that can interact through the following ligands: CCL2, CCL3, CCL4 and CXCL8."。也就是说，这一节不是无偏的配体—受体普查，而是先选定了四个趋化因子再做配对查询。正文与摘要把结果表述为"aging muscle microenvironment in immune cell attraction"，读起来像是对整个微环境通讯网络的分析，实际范围窄得多：所有其他配体—受体对（包括肌肉与免疫之间的细胞因子、生长因子、Notch、Wnt 等）都不在检索范围内。方法上先定配体再查受体本身没有错，问题在于结论的措辞没有随之收窄——"immune cell attraction"这一概括超出了四个趋化因子所能支撑的范围，且筛选这四个配体的依据（是否来自前文 DEG 结果的 top 排名）正文没有交代。

### 无法核实（需补充材料）

17 位供体逐一对应的年龄、性别、BMI、通气时长与 DBD/DCD 类型（正文只说见 Supplementary Table 1）；Fig. 2d 为何是 5 与 7 位供体；Fig. 4c 剔除三位供体后的实际样本量；分型阈值 0.5 的敏感性分析；单细胞层面的 t 检验（Fig. 2m "P value: unpaired two-tailed t-test"）以细胞还是以供体为单位；小鼠 3 与 5 只的性别与年龄匹配；中英两队列的可比性评估——正文与图注均未提供，本批判无法核实。

DeepSeek
