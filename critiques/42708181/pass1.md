# 克服肌成纤维细胞内在屏障实现心肌梗死后高效心脏重编程（*Circulation*，2026）
证据基础：全文（*Circulation*，2026；DOI: 10.1161/circulationaha.126.078415）

## 第一遍：研究设计与统计

### 起点设计是本篇最扎实的部分

把 PDGFRα⁺ 心脏成纤维细胞（CF）从梗死心脏中分选出来，再用 Postn-MCM;R26-tdTomato 把损伤后活化的肌成纤维细胞（MF）与静息 CF（QCF）区分开，两者来自同一颗心脏、同一批分选、同一轮感染——这是一次真正的配对比较，不是拿新生小鼠 CF 与成年梗死心脏 CF 相比。Methods 交代 PDGFRα⁺ 占分选细胞的 ≈85%，其中约一半为 Postn-tdTomato⁺（Figure 1B），并且用 EGFP 病毒证明两类细胞感染效率相近（Figure S1D、S1E），五个重编程因子的转录水平也相当（Figure S1C）。把"效率低"从"病毒没进去"里剥离出来，这一步做得比同类研究干净。

### 图注里的 n 有三种含义，正文一律写成 n

Figure 1D 的 n=3、Figure 2F 的 n=3、Figure 3C 的 n=3、Figure 5A 的 n=4，都只写"n"；Figure 2D 同一组免疫染色突然变成 n=6，而紧邻的 Figure 2B（同一批 shRNA 筛选）仍是 n=3。到 Figure 2R 才出现"n=3 biologically independent samples per group"这种明确表述。也就是说：读者无法判断 n 指的是一只小鼠分出的细胞、一次独立分选，还是同一批细胞的三个孔。若为孔，SEM 被系统性压小；若为小鼠，则 3 只小鼠不足以支撑 Figure 2B 里九个候选基因各一条 shRNA 的横向量化。全文没有样本量估算，也没有说明 3 从何而来。

### shRNA 筛选只保留"敲低最深"的一条

Methods 写每个候选基因构建 2–5 条 shRNA，以 qPCR 选出敲低效率最高的一条进入重编程实验（Figure S2A 给出效率）。这一步同时引入两种偏倚：其一，敲低最深的 shRNA 往往也是最容易产生脱靶表型的克隆；其二，筛选终点只有 cTnI⁺ 计数一个读数（Figure 2B，n=3），九个候选之间的差别没有区间估计。作者后来补了 shRNA 抗性突变体的回补（Figure S2M–S2O），这是对脱靶的有力回应，但它只针对 Meox1，无法追溯筛选阶段是否漏掉了被单条 shRNA 假阴性掩盖的候选。

### 两套差异表达阈值并存

Figure 2R 的 RNA-seq 热图用 FDR<0.1 且倍数>2；到 Figure 4A 与 MEOX1 占据取交集时，阈值放宽为校正 P<0.1 且 |log2FC|>0.2。0.2 的对数倍数约为 1.15 倍，已接近技术噪声水平。取交集后的基因集合再被投射到单细胞命运轴上做 Spearman 相关（Figure 4G），集合的边界随阈值漂移，而正文把结果表述为"MEOX1 结合并稳定一个纤维化程序"，没有给出阈值敏感性分析。同一批数据换一个 cutoff，KD-down 与 KD-up 两侧的构成会明显改变。

### CUT&Tag 比较的是过表达组，不是内源蛋白

Figure 4B 的图注写明 IGV 轨迹比较"vector control 与 MEOX1-OE 组"。用外源过表达得到的占据峰去解释内源 MEOX1 在梗死后 MF 中的生理占据，中间缺一步：需要在内源水平（或至少在 shMeox1 背景下）做同样的 CUT&Tag，才能说明这些峰在病理状态下真的被占据。此外，正文给了"约 31% 峰位于启动子区"这一概括，但峰 calling 参数、输入对照、生物学重复数都在补充方法里，本批判无法核实。

### 变异体命名与描述互相矛盾

正文写"MEOX1Q219E variant with abolished DNA binding function through a glutamine to glutamate conversion at residue 50 of the homeodomain"，Figure 3A 图注重复了同一句。名称标 219、描述指第 50 位，两者必有一处笔误。这不只是排版问题：Q219E 是文献中常用的 DNA 结合缺陷突变，读者需要知道本文构建的究竟是哪一个残基被替换，才能判断"DNA 结合依赖"这一结论是否成立。正文也没有给出该突变体的 DNA 结合实验（EMSA 或启动子报告基因），只用 cTnI/cTnT 读数反推"结合能力已废除"。

### 体内读数的计数单位与统计对象

Figure 7E 以"每张切片 ZsGreen⁺tdTomato⁻cTnI⁺ 细胞数"为读数，MGTM+shCtrl 为 ≈10.80、MGTM+shMeox1 为 ≈51.72，图注写 n=5 independent biological replicates。问题在于：一只心脏取几张切片、每只动物是否先取均值再进组、切片是否来自相同解剖层面（L1–L4 只用于 Masson），都没有交代。若把切片当独立样本，同一只动物的细胞会被重复计入，方差被低估。

### 超声与组织学：有盲法，缺基线校正

Figure 7I 明确写了超声测量与分析采用盲法，Masson 定量也写"blinded"，这是加分项。但 LVEF 在 5 天时点已经测过（Figure 7K 的时间轴为 0 天、5 天、2 周、4 周、8 周），却没有把 5 天 LVEF 作为协变量或分层因素；梗死面积本身也未见按组匹配的说明。8 周时 34.4% 对 23.3% 的差值里，有多少来自结扎部位与范围的组间差异，无法从文中拆开。三组比较用了 Tukey，但 Figure 7O 又改用 Dunnett，选择依据未说明。

### 排除增殖这一混杂，处理得对

Figure 3M–3O 与 Figure S3B 用细胞计数、Ki67 染色与 Aurkb 表达三条线说明 shMeox1 并未加快增殖，把"效率提高"与"细胞变多"分开。这是本领域常被忽略的一步，作者主动做了，且如实写出 Ki67 有显著但幅度仅 ≈0.13 倍的变化。

DeepSeek
