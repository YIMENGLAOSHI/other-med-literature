# LncRNA KCNQ1OT1 通过 miR-491-5p/TPX2-RNF2 轴增强肺鳞癌细胞放疗抵抗（*Journal of Thoracic Disease*，2022）
证据基础：全文（*Journal of Thoracic Disease*，2022；DOI: 10.21037/jtd-22-1261，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标题里的"TPX2-RNF2 轴"没有任何实验支持

标题与摘要把机制写成"the miR-491-5p/TPX2-RNF2 axis"，结论段又写成"TPX2 or RNF2"。可全文没有一项实验考察 TPX2 与 RNF2 之间的关系：既无共免疫沉淀，也无一方敲低后另一方表达变化的检测，更无两者同时敲低是否叠加的 epistasis 实验。Figure 5E、5F 只是分别显示 miR-491-5p 过表达后 TPX2 与 RNF2 蛋白各自下降，Figure 6B 同样只是两条平行条带。两个并列的靶基因被一个连字符写成一个"轴"，读者会误以为存在上下游关系。结论段自己写成"TPX2 or RNF2"，说明作者清楚这是两个独立分支，标题却选择了更强的表述。

### 抗辐射表型的因果归属没有排除"筛选副产物"

SK-MES-1R 与 NCI-H226R 是通过反复照射加压筛选出来的。这种筛选会在全基因组层面造成大量改变：DNA 修复能力、细胞周期检查点、凋亡阈值、甚至细胞系身份漂移都可能被选中。作者观察到 KCNQ1OT1 在其中升高，又通过敲低使其部分回落，这是标准的"标志物＋必要件"逻辑，但缺两件事：一是没有在亲本细胞中直接过表达 KCNQ1OT1 看是否足以诱导抗辐射（若过表达即可致抗，因果链才完整）；二是没有报告两株抗辐射细胞与亲本细胞在倍增时间、形态、STR 身份上的比较，无法排除筛选过程中发生的其他固定改变。以目前的证据，"KCNQ1OT1 与抗辐射表型共变并且是其维持所必需"可以说，"KCNQ1OT1 增强放疗抵抗"则说过了一步。

### 全部证据停留在两株细胞系，无动物与人体样本

`Conclusions` 写"In the future, this conclusion will be further validated in clinical and in vivo samples"，等于承认没有体内数据。全文也没有任何患者标本：没有 LUSC 组织芯片、没有配对癌与癌旁、没有放疗前后活检、没有生存关联。因此这条通路在人体肿瘤中是否成立、KCNQ1OT1 的表达是否真的与临床放疗抵抗相关，完全未知。而引言引用文献 18 已报告 KCNQ1OT1 在 NSCLC 中上调并与临床病理相关，本文本可以把这批公共数据或自有标本接上，却没有做。以两株细胞、单一 siRNA 靶点、单一检测平台的组合，结论的适用范围仅限于"这两株经过体外加压的细胞"。

### 机制链条中实测与推断的比例

逐环看：KCNQ1OT1 在抗辐射细胞中升高（实测，Figure 1C）；核质分布（实测，Figure 1D、1E）；敲低后增殖下降（实测，Figure 2）；照射后凋亡增加（实测，Figure 3C–F）；miR-491-5p 为直接靶点（荧光素酶与 AGO2-RIP，实测，Figure 4）；TPX2、RNF2 为 miR-491-5p 靶点（荧光素酶，实测，Figure 5A、5B）；敲低后二者下降（实测，Figure 6B）。推断部分则包括：KCNQ1OT1 作为 ceRNA"海绵"吸附 miR-491-5p（RIP 只显示 AGO2 复合物中的富集，未测游离 miR 的可用量，也未做过表达 KCNQ1OT1 是否降低 miR 靶基因的剂量效应）；TPX2 与 RNF2 各自如何导致抗辐射（无功能回补，如 TPX2 或 RNF2 回补能否救回敲低表型）。链条前半段扎实，后半段仍是"表达相关"。

### 与既有文献的关系被简化

讨论引用文献 76 报告"silencing of RNF2 could promote the radiosensitivity of NSCLC"，这与本文"RNF2 高表达导致抗辐射"方向一致，属互相支持；但讨论没有处理一个更关键的矛盾：RNF2 是 PRC1 复合物的催化亚基，主要功能是组蛋白 H2A 泛素化与转录抑制，其促癌机制通常被解释为抑制分化基因，而本文把它直接安放在"放疗抵抗"的下游，既未测 H2A 泛素化水平，也未讨论它如何影响 DNA 修复。同样，TPX2 是纺锤体装配因子，其与放疗抵抗的联系通常经由有丝分裂灾难与 Aurora A，本文也没有涉及。两个靶点各自都有成熟的机制解释路径，作者一条都没有走，只停留在"表达升降"。

### 结论段的用词比数据更硬

摘要结论写"LncRNA KCNQ1OT1 was associated with the radioresistance of radioresistant LUSC cells"，用的是 associated，尚可；但同一句后半段写"the lncRNA KCNQ1OT1/miR-491-5p/TPX2-RNF2 axis might be used as a therapeutic target to enhance the radiosensitivity of radioresistant LUSC cells"，从两株细胞跳到"治疗靶点"。结论段则写"We demonstrated that lncRNA KCNQ1OT1 could markedly induce the radioresistance of LUSC by directly targeting miR-491-5p to reduce TPX2 and RNF2 expression"，"demonstrated"与"induce"都是强因果动词，而支撑它们的只有敲低后的表型回落。对一篇没有体内验证、没有临床样本、没有回补实验的研究，"demonstrated…induce"应降为"提示…可能参与"。

### 无法核实（需补充材料）

亲本细胞过表达 KCNQ1OT1 是否足以诱导抗辐射；TPX2 与 RNF2 的回补或双敲实验；两株抗辐射细胞与亲本的倍增时间、STR 与核型比较；H2A 泛素化或 Aurora A 相关读出；任何人体标本或公共队列的表达与预后分析；miR-491-5p 过表达对游离 miR 库的影响——正文均未提供，本批判无法核实。

DeepSeek
