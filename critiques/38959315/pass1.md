# FRMD3 经 Notch 通路控制乳腺上皮细胞命运决定（Science Advances，年份未标注）
证据基础：全文（Science Advances，年份未标注；DOI: 10.1126/sciadv.adk8958）

## 第一遍：材料、分组与统计口径

### 组织芯片的评分与切点没有落到可复核的层面
Methods 写 TMA（HBr-Duc140Sur-01）由"two pathologists blind to cancer outcomes"打分，等级为 0、1、2、"3 or 4"——最高两级被并成一档，等于把"强"与"极强"压平，而全文没有给两位阅片者之间的一致性（κ）。Fig 1E 的生存曲线只标 P<0.05（log-rank），既无 HR 也无 95% CI，切点怎么取（中位？最优？）正文与图注都没有交代。到 Fig 1F 换成 KM plotter 的 2032 例、下四分位、cutoff 112，终点从 OS 改成 RFS。同一篇文章拿两套人群、两套切点、两个终点去支撑同一句"low FRMD3 predicts poor outcome"，两个 P 值无法放在同一把尺子上读。Fig 1B 的分期标注写成"stage VI n = 4"，罗马数字错位，且 4 例在统计上不足以支撑任何趋势。

### 转录组比较没有做分层
Fig 1A 用 t 检验直接比 114 例正常乳腺与 1082 例浸润性导管癌。TCGA 的正常样本多为癌旁，个体间年龄、绝经状态、肿瘤纯度差异都大，而作者既未按分子亚型分层，也未把纯度或年龄放进模型。FRMD3 在 basal-like 与 luminal 之间本就表达不同，1A 的"显著降低"很可能是亚型构成差异的投影，而不是癌与正常的对比。Fig 1C 的甲基化比较（85 对 668）同理。

### "n"在不同图里指三种不同的东西
Fig 8B 报 n=17（Frmd3−/−）与 n=37（WT），统计单位是细胞，检验是 unpaired t test，P 标到 ****P<0.00001；但这 54 个细胞来自几只小鼠、每只取几张切片，正文没有写。以细胞为 n、以小鼠为处理单位，是典型的伪重复：同一只小鼠的细胞共享切片厚度、染色批次与成像参数，彼此并不独立。Fig 3D、3E 的类器官球数写作 means ± SD（n=5），Fig 6G 写作"Six scopes pre-group"——五个球、六个视野，都是技术重复，不是五只、六只动物。

### 多组设计被压成两两 t 检验
Methods 的 Statistical analysis 只有 Student's t test 加 Kaplan-Meier 两句。可 Fig 1B 有四期、Fig 5H 有 0、1、2、4 mM 四个浓度、Fig 3G 的克隆数与 Fig 5B/5E/5F 的组间比较都超过两组，一律没有方差分析，也没有多重比较校正。Fig 4A 的肿瘤潜伏期给了 n=14 与 n=12，却不给 P 值；Fig 4J 的肿瘤体积明确写"single-tailed student t test"，单尾的方向性在文中找不到事先依据。

### 单只小鼠支撑一次全转录组
Microarray 一节写"sorted Lin− MECs from 8-week-old Frmd3−/− female mice and WT littermate"——单数。以一对小鼠的芯片跑 GSEA、再按 FDR<0.05 与 fold change≥2 筛差异基因，得到的"basal/EMT 签名富集"无法与个体差异分开。scRNA-seq 的 Fig 5I 标 n=4，却没说明是 2 对 2 还是四只混池；Harmony 去了批次，但若基因型与测序批次共线，去批次的同时也可能把要看的效应一并去掉。

### 移植与药理学两处硬伤
Fig 3I 的极限稀释移植只给一句"frequency of mammary repopulating unit is similar"，既无 ELDA 算出的频率，也无 95% CI，读者无法知道"相似"是在什么精度上成立的。Fig 5H 用丙戊酸钠"activates the Notch pathway"，浓度 1、2、4 mM：丙戊酸是 HDAC 抑制剂，1 mM 以上已超出常规体外浓度一个量级，以这种多效药物论证"Notch 介导"过于宽松，缺一个更特异的 Notch 激活或抑制对照。

### 互作蛋白组缺对照
Fig 6A 用 Flag-FRMD3 拉下 907 个蛋白，文中没有 IgG 或空载体的对照描述，也没有给质谱的 FDR 与重复次数。从 907 个候选里挑出 Disheveled-2，再回头讲"发现"，读者无法判断这一步的假阳性率。

DeepSeek
