# 甘氨鹅脱氧胆酸经 S1PR2 诱导肝祖细胞向癌相关成纤维细胞分化促进肝癌发生（Biomarker Research，年份未标注）
证据基础：全文（Biomarker Research，年份未标注；DOI: 10.1186/s40364-025-00873-0）

## 第一遍：设计、分组与统计

### 动物实验的分组表里少了两条臂
Methods 只有一句"JTE-013 was intraperitoneally injected 1 h prior to GCDCA infusion at a dose of 2 mg/kg"，Fig 5C 与 Fig 7C 都标 n=5 per group。可分组是 DEN+PBS、DEN+GCDCA、DEN+GCDCA+胆苯烯胺、DEN+GCDCA+JTE-013，缺"DEN+JTE-013（无 GCDCA）"这一臂，也缺"S1PR2 激动剂单独"的阳性对照。缺前一臂，就无法判断 JTE-013 的护肝效果是专门抵消了 GCDCA 的那部分，还是它本身对 DEN 模型有非特异作用；缺后一臂，"GCDCA 经 S1PR2 起作用"只有拮抗端、没有激动端的证据。每组 5 只，做的是 4 周干预加 12 周终点，效应量稍小就会落在噪声里。

### 胆苯烯胺到底给了哪些组，全文说不清
Methods 写"To reduce endogenous BA reabsorption, DEN-treated rats were fed a diet containing 1.2% cholestyramine"，读起来像所有 DEN 组都吃；Results 又说"the cholestyramine combination group showed significantly reduced tumor incidence"，像是一个单独的联合组。若对照组也吃了胆苯烯胺，那 Fig 5B 的"GCDCA 增加瘤数"是在已把内源胆汁酸压低的背景下得到的，外推会变；若只有联合组吃，则联合组与 GCDCA 组之间同时变了两个因素。这一句必须写死，否则 Fig 5 的所有比较都无从解释。

### 终点是"最大瘤径体积"，不是负荷
Fig 5B、7B 用"maximum tumor volume reaching 20 mm³"与"nodule counts"作主终点。20 mm³ 在 12 周的 DEN 模型里属于很小的病灶，把它称作 tumor 需要病理分级支撑；文中给的是 H&E 描述（"scattered tumor cells forming small solid clusters"），没有分期、没有增生结节与癌的鉴别标准，也没有病理医师的盲法阅片。以最大而非均值作终点，还会让单个大结节主导组间差异。

### 14 例人的胆汁酸比较没有配对
Methods 写"Samples were collected from 14 patients with primary liver cancer"，Fig 4A 比较肿瘤组织（约 70 nmol/g）与癌旁（1–10 nmol/g）。同一位患者的癌与癌旁是配对数据，应当用配对检验；图注只给"*p<0.05, ***p<0.001"两个星号级，没说哪个比较对应哪个 P，也没给每例的配对差。把 nmol/g 直接换算成"~70 µM"并据此设定体外 100 µM 的剂量，隐含了"1 g 组织≈1 mL 细胞外液"的假设，而这个假设文中没有论证。

### 单细胞分析的样本数与批次
Fig 1A 的时间轴是 0、4、8、12 周，共 37 930 个细胞，但没有写每个时间点几只大鼠、是否混池。人源部分把 GSE125449、GSE136103、GSE159977 三套数据合并（Supplementary Fig. S1），合并前是否做批次校正、用什么方法，Methods 只在 CIBERSORTx 一节提了一句"batch effect correction"，单细胞部分没有交代。不同平台、不同建库版本的整合若不控制批次，HPC 与 CAF 的比例变化可能来自数据集构成而非疾病阶段。

### 拟时序被当成谱系证据
Monocle 3 的结果被写成"we identified…originate from HPCs differentiation"。拟时序只给出表达状态的排序，不给出方向；把 HPC 放在轨迹起点，是因为作者先假定了 HPC→CAF。要证明来源，需要体内谱系追踪（如 Sox9-CreERT2 标记 HPC 后观察 α-SMA+PDGFRA+ 细胞是否带标记），本文没有。这一条是第一遍里最该被追问的设计问题：轨迹分析与"来源"之间隔着一次命运图谱实验。

### CIBERSORTx 的分组阈值自相矛盾
Methods 写"Based on the median of relative cell abundance, samples were divided into high-abundance (> 50%) and low-abundance (≤ 50%) groups"。按中位数分组意味着两组各占一半样本，与括号里的 50% 阈值不是一回事；读者无法判断是高表达组真的超过了某个构成比例，还是仅仅高于中位。参考矩阵如何选（"An appropriate cell type reference matrix was selected"）、是否自建、包含哪些细胞类型，全部缺失。用 bulk 反卷积得到的相对比例再去做"比例越高预后越差"，结论对参考矩阵的依赖度很高。

### 生存分析只报了 P
Fig 3C–H 六条曲线，P 从 0.00062 到 0.6，均只给 log-rank P，没有 HR、没有 95% CI、没有多变量校正（分期、病因、治疗），也没有对 3 个亚型 × 2 个队列共 6 次检验做校正。TCGA-LIHC 的随访与治疗信息本可纳入 Cox 模型，文中没有做。

### 体外剂量与干预浓度
WB-F344 是 rat liver progenitor cell line，不是原代 HPC；100 µM GCDCA 处理 7 天与 14 天，只给了一个浓度做表型（Fig S3A 声称试过 1、10、100 µM，但正文只写"cells gradually exhibited…on the 14th day after 100 µM"）。JTE-013 体外用 10 µM，这个浓度在文献中已接近非特异区间；体内 2 mg/kg 与体外 10 µM 之间没有剂量桥接。

DeepSeek
