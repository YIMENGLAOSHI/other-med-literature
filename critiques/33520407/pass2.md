# NFATc3 通过正向调控 RIG-I 介导的干扰素转录抑制肝癌发生与 HBV 复制（*OncoImmunology*，2020）
证据基础：全文（*OncoImmunology*，2020；DOI: 10.1080/2162402x.2020.1869388）

## 第二遍：证据强度与结论边界

### "直接结合"这句话由一张半定量 ChIP 单独承担

摘要与结论都写 NFATc3 "directly binds to the promoter regions of IFNL1 and IFNB1"。支撑这一措辞的是 Figure 5d：在 HEK293T 细胞中转染 flag 标签的 NFATc3，48 小时后做 ChIP，再用半定量 PCR 读条带，以积分光密度比较。三点限制没有被讨论：其一，ChIP 在 HEK293T（胚肾细胞）而非肝细胞或肝癌细胞中完成，染色质环境与肝脏不同；其二，被沉淀的是过表达的标签蛋白，不是内源 NFATc3；其三，读出方式是凝胶条带的灰度，没有 qPCR 富集倍数、没有 IgG 对照的定量、没有输入 DNA 的标准化。报告基因的位点突变（T/AGGAAA→T/ACCTTT）确实能说明该序列对转录激活是必需的，但"必需"与"被占据"是两件事。要支撑"直接结合"，最低限度需要在内源表达肝细胞中做 ChIP-qPCR，并给出富集倍数与阴性区域对照。

### 缺一个钙调磷酸酶依赖性的检验

NFAT 家族的核转位由钙调磷酸酶去磷酸化驱动，这是该家族最核心的调控特征。本文的通篇设计建立在"过表达 NFATc3"之上：转染质粒后 36–48 小时测启动子活性、测 IFN 与 ISG。过表达可以绕过生理性的钙信号与钙调磷酸酶，直接把蛋白量堆到足以入核的水平，因此"NFATc3 上调 IFN"这一现象在本文中无法区分于"过量核内 NFATc3 的非特异转录效应"。全文没有使用环孢素 A 或 FK506，也没有测 NFATc3 的磷酸化状态或钙流入。Figure 8b、8d 显示 SeV 感染后核内 NFATc3 增加，这是全文最接近生理调控的一处证据，但没有钙调磷酸酶抑制剂的反证，它仍只是相关性。

### IFN 依赖性只由一种拮抗剂支撑

Figure 6 用 B18R（200 ng/mL）阻断后，NFATc3 对增殖与 HBV 复制的抑制被"逆转"，据此得出"IFN 依赖"。B18R 是痘病毒编码的 I 型干扰素结合蛋白，本文引用的文献也提示其对 III 型 IFN 有抑制作用，但一种可同时结合多类 IFN 的蛋白无法把 I 型与 III 型分开。本文的核心发现恰恰是 IFNL1（III 型）在 KO 细胞中下降最显著（Log2FC 2.21），而 IFNB1 在 RNA-seq 中未见差异。要说明是哪一个 IFN 在起作用，需要 IFNAR1 或 IL28RA 的敲低/敲除，或针对 IFN-λ 的中和抗体，这些都没有做。因此"in an IFN-dependent manner"应降为"依赖 I/III 型 IFN 受体通路"。

### 抑癌结论与自己的临床数据并不一致

Results 明确写"we investigated the correlations between the expression status of NFATc3 and clinical parameters including tumor size, tumor number, TNM stage and BCLC stage, but no significant correlation was found (Table S2)"。与此同时，标题、摘要与讨论反复使用"tumor suppressor"与"inhibits hepatocarcinogenesis"。一个在 75 例 HBV 相关 HCC 中与任何进展指标都不相关的基因，被称为抑癌基因，依据只有细胞增殖/迁移实验与一个边缘的生存关联（TCGA P = .048、本队列 P = .021）。这在逻辑上不是不可能——抑癌基因的临床相关性可以被随访长度、治疗背景稀释——但作者需要解释这种不一致，而不是把它放在补充表里一笔带过。

### 病毒学结论停在瞬时复制模型

在体证据是 HDI 共转 1.2× HBV 质粒与人 NFATc3 表达质粒，第 3、5、7 天测血清 HBsAg、HBeAg。这是一个瞬时转染模型：HBV 基因组不以 cccDNA 形式稳定存在，病毒复制在两周内自然衰减，而观察窗只有七天。在这样的模型里，"NFATc3 降低 HBsAg"可能只反映转染效率或质粒拷贝数的差异，而不是对病毒复制的抑制。作者在讨论中承认"further studies are needed to confirm … in HBV model systems that recapitulate natural infection process"，这句限定是诚实的，但摘要没有带上它。同样，细胞层面的四种 HBV 指标（HBsAg、HBeAg、上清 HBV DNA、3.5 kb RNA）都来自瞬时共转，Hep3B 本身整合 HBV 基因组、HepAD38 为 tet-off 诱导表达，两者都不能代表 cccDNA 驱动的自然感染。

### 相关性的方向可以被反过来读

Figure 3e 把患者按癌旁组织 NFATc3 表达的中位数分成高低两组（各 18 例），比较血清 HBV DNA。作者的读法是"NFATc3 低→病毒载量高→NFATc3 抑制病毒"。但同样成立的读法是"病毒载量高→肝内 IFN 通路被强烈激活→NFATc3 被诱导升高"，即病毒载量是因、NFATc3 是果。本文的体外实验（SeV 感染上调 NFATc3、MAVS/IRF7 过表达促其入核）恰恰支持后一个方向：NFATc3 是 RIG-I 通路的下游靶点。两个方向在本文的数据里都存在，作者只叙述了对自己有利的那一个。

### 与既有文献的关系被简化成"首次"

讨论称 NFATc3 在 pDC 中调控 I 型 IFN 已有报道，本文的推进是把它扩展到肝细胞，这一点成立。但"in hepatocytes"这一限定在摘要中被省略，读者容易理解为 NFATc3 在免疫细胞与实质细胞中的作用一致。实际上，肝细胞不是专业的 IFN 产生细胞，其 IFN 产量比 pDC 低两到三个数量级，本文也只在 SMMC7721 中检出 IFNL1 与 IFNB1，IFN-α 家族低于检测限。这意味着"肝细胞自分泌 IFN 足以抑制 HBV"这一命题的生理权重，可能远小于 pDC 来源的 IFN；文中没有对此做任何定量比较或讨论。

### 缺的三项实验决定了结论能写到哪里

其一，肝细胞特异性 NFATc3 敲除小鼠加 HBV 感染（或 AAV-HBV），观察四周以上的病毒载量与 cccDNA——这是唯一能把"细胞实验里的现象"变成"体内的抗病毒功能"的设计；其二，IFNAR1/IL28RA 缺失背景下的回补实验，用来把"IFN 依赖"落到具体受体；其三，患者肝组织的 NFATc3 免疫组化与 HBV 载量、炎症分级的配对分析，用来替代目前仅有的 qPCR 相关。三项都不做，"RIG-I/NFATc3/IFNs 轴"就仍是体外重建的模型，而不是在体验证的机制。

DeepSeek
