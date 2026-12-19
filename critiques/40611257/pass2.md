# 靶向七肽重复序列与融合肽的纳米颗粒疫苗经鼻内免疫诱导抗 SARS-CoV-2 变异株的黏膜免疫（*Journal of Nanobiotechnology*，2025）
证据基础：全文（*Journal of Nanobiotechnology*，2025；DOI: 10.1186/s12951-025-03582-w，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 没有测到病毒，被写成了保护力相当

`Fig. 4F-G` 的两张图里，FP-HR5-NP 组与 Bivalent-RBD-NP 组的点都压在检测限以下，铁蛋白组则高企。正文由此写"three-dose intranasal vaccination with FP-HR-NP provided protection comparable to systemic Bivalent-RBD-NP immunization, as both FP-HR-NP and Bivalent-RBD-NP exhibited undetectable viral RNA levels"。这句因果链是断的：两个处理都落到测量下限，只能说明两者都没有可检出的复制，不能说明两者的残余病毒量接近——真实值可能是零，也可能是接近检测限，而检测限本身没有给出拷贝数。要支持"comparable"，需要空斑滴定、亚基因组 RNA、或把 LOD 压低一个数量级；本文三者皆无。同一句还漏了一个"5"，把 FP-HR5-NP 写成 FP-HR-NP，这类笔误出现在结论句上会让人怀疑其他名称是否也被简写过。

### 免疫学指标再漂亮，也没有和保护连起来

论文花了 `Fig. 2` 与 `Fig. 3` 两大张图描述血清 IgG、BALF sIgA、FRNT50、GC B、Tfh、BRM、TRM，`Fig. 4` 只给三张结果。全文没有一处把免疫指标与病毒载量放在同一个坐标里做相关分析：没有 IgG 滴度对肺内 RNA 拷贝数的散点，没有 FRNT50 与剩余病毒量的回归，也没有把动物按抗体高低分层再比载量。于是"黏膜免疫介导了保护"这一句只是时序上的并置。疫苗研究的常规做法是给出保护相关物（correlate of protection），即使样本量小，也可以报告个体层面的配对数据；本文把两组数据分置两图，读者无法自行配对，因为 `Fig. 4` 的动物编号没有与 `Fig. 2` 的动物编号对应。

### 人体样本只证明保守区可被识别，不证明疫苗能诱导

`Fig. 1C-D` 用"non-infected individuals (n = 5) and Omicron convalescent patients (n = 26)"证明康复者血清中有 FP 与 HR5 特异的 IgG；`Fig. 3A-B` 用同一批康复者的 PBMC 做 IFN-γ ELISpot，证明 FP/HR1/HR2 肽池能刺激 T 细胞。这两项合起来支持的是"这些区域在自然感染中具有免疫原性"，而论文用它们为疫苗设计背书，逻辑上跨了一步。更具体的问题有三：其一，ELISpot 没有报告阴性对照孔的本底与阳性判定阈值（通常以刺激指数或每百万细胞的斑点差界定），只有"Strong T-cell responses were observed"；其二，26 例康复者的采样时间、疾病严重度、是否接种过疫苗全部未交代，Omicron 突破感染者的 spike 特异性 T 细胞本底很高，本底若不扣除，信号可能被高估；其三，没有 HLA 分型，也没有做单肽段解卷积，因此无法知道反应落在哪些表位上，而讨论中恰恰把"map the T cell reactive epitopes"列为未来工作——说明作者清楚这一步没做。

### 驻留记忆细胞的定义依赖一次五分钟的静脉注射

方法写"Mice were intravenously (IV) administered anti-CD45 antibody (2 µg per mouse) 5 min before euthanasia to exclude circulating immune cells"，随后把 IV 抗体阴性的 CD69⁺CD103⁺ 细胞计为 TRM、把 IgG1⁺CD38⁺ 与 IgA⁺CD38⁺ 计为 BRM。这里有两个未交代的点。第一，标记效率没有报告：没有给出血管内 CD45⁺ 细胞的比例、也没有给出未注射抗体时的对照，因此"IV 阴性"是否真的等于"组织驻留"无从判断；肺组织灌洗不彻底时，血管内的细胞可能未被抗体充分标记，从而被误计为驻留细胞。第二，"antigen-specific"的界定是"after pulsing with the SARS-CoV-2-spike peptide library"，用的是商业 spike 肽库（"GenScript, RP30223CN"），而非本研究设计的 FP/HR1/HR2 肽池。用全长 spike 肽库去刺激一个只含 S2 片段（FP 加 HR1/HR2）的疫苗免疫细胞，特异性信号的来源与强度都会与靶抗原不匹配。

### 两剂与三剂不是同一场实验，剂量结论无从比较

正文先写两剂方案："hACE2 transgenic mice received intranasal immunization with 10 µg FP-HR5-NP at weeks 0 and 3 ... challenged with sublethal dose (2 × 10⁴ FFU) of authentic Omicron BA.2 or BA.5 variants. The two-dose regimen fell short"；再写三剂方案在 0、3、6 周，攻毒用"authentic Omicron or Delta variants"。两次攻毒的毒株组合不同（BA.2/BA.5 对 Omicron/Delta），动物批次不同，阳性对照也不同（两剂实验没有 Bivalent-RBD-NP 组，三剂实验有）。因此"三剂优于两剂"这一被写入讨论的结论（"the three-dose intranasal regimen is required to achieve adequate protection"）没有直接对照：要证明剂次的效应，需要在同一批动物、同一毒株、同一时间点上比较两剂与三剂。目前的写法把一个跨实验的比较当成了剂量效应。

### 机制一环未拆：没有清除、没有转移、没有黏膜抗体功能试验

如果保护真由黏膜免疫介导，至少可以做的验证有三条：用抗 CD8 抗体清除 T 细胞后看保护是否消失；把免疫鼠的血清或 BALF 被动转移给 naive 鼠看是否转移保护；测 BALF 中 IgA 对同源病毒的中和活性。本文一条都没做。已有的证据是相关性的三层叠加——抗体升高、驻留细胞增多、病毒载量下降——而这三者在本实验里是同一批动物的同一时间点，无法区分谁是因。讨论中"which could synergize with the mucosal humoral immune responses to mediate potent protection"用了 could，措辞本身是谨慎的，但摘要写"providing broad defense against SARS-CoV-2 variants"，语气又回到确定。

### 安全性一项未测，而鼻内接种最需要这一项

全文没有任何毒性指标：没有体重曲线，没有局部（鼻腔、嗅上皮、嗅球）病理，没有攻毒后肺外组织（心、肝、脾、肾、脑）的病毒 RNA 或病理，也没有佐剂 c-di-GMP 单独对照的炎症读数。鼻内疫苗的已知风险恰恰集中在嗅球与中枢神经系统通路，而本文的 HE 只做肺。方法中提到内毒素"less than 10 EU/dose"，这是唯一的安全性数据，且是生产过程指标而非动物观察指标。讨论与摘要均未提安全性局限，结论直接指向"promising candidate for a universal COVID-19 vaccine"，从数据到这一表述之间的跨度，是本文最需要收紧的地方。

### 变异株覆盖只有两个，而"广谱"是对着整个沙贝病毒属说的

摘要第一句就用"diverse strains"与"broad defense"，讨论用"universal COVID-19 vaccine"。实测的攻毒株只有 Delta 与 Omicron（BA.2/BA.5），中和只对 BA.5。引言强调 FP 与 HR2 在所有变异株中保守、HR1 相似性"over 96%"，这个论据本身成立，但它支持的是"抗原序列保守"，不等于"诱导的抗体能覆盖所有变异株"。要支撑广谱，至少需要一组交叉中和面板（原始株、Alpha、Beta、Gamma、Delta、Omicron 各亚系）与一组 S2 表位突变株的逃逸实验。本文两者都没有，因此"variant-proof"目前是一个设计假设，而不是实测结论。

DeepSeek
