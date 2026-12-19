# 癌睾抗原 MAGE-C2 结合 Rbx1 并抑制泛素连接酶介导的 cyclin E 降解（*Oncotarget*，2015）
证据基础：全文（*Oncotarget*，2015；DOI: 10.18632/oncotarget.5973）

## 第二遍：证据强度与结论边界

### 缺一个"结合不了"的突变体，机制归因无法闭合

全文的因果主张是"MAGE-C2 结合 Rbx1→抑制 SCF 的 E3 活性→cyclin E 不被降解"。要闭合这条链，最直接的实验是找到一个仍能进入细胞核、但不再结合 Rbx1 的 MAGE-C2 突变体，看它是否失去稳定 cyclin E 的能力。本文做了三个缺失突变体（Δ31–147、Δ148–314、Δ245–373），结果全部仍然结合 Cullin1/Rbx1（Supplementary Figure S3），作者据此写 "there are multiple Cullin1/Rbx1 binding sites on MAGE-C2"。这等于自己证明了无法用截短体做分离功能实验，却没有改用点突变（例如针对 MAGE 同源域中与 RING 结合的关键残基），也没有做 Rbx1 敲低后 MAGE-C2 是否仍能稳定 cyclin E 的对照。缺这两个实验，"经由 Rbx1"这一环仍是相关而非因果。

### 没有体外重构的泛素化反应

SCF 的 E3 活性完全可以在体外重构：纯化 Cullin1–Rbx1–Skp1–Fbw7、E1、E2（UbcH5）、泛素、ATP 与底物（磷酸化的 cyclin E），加或不加纯化的 MAGE-C2，看多聚泛素链的生成速率。本文已经具备条件——GST-MAGE-C2、GST-Rbx1 都在大肠杆菌中表达并纯化过（Fig. 1C），Cullin1 也能体外翻译——却没有做这一步，只做了细胞内共转染加 MG132 的泛素化印迹。细胞内体系无法区分"MAGE-C2 直接抑制 E3 催化"与"MAGE-C2 改变了 Fbw7 与底物的结合、或改变了细胞内 MG132 的有效浓度/蛋白酶体负荷"。

### 三个重叠缺失体的阴性结果被读成"多结合位点"

三个突变体的缺失区间并不互斥：Δ148–314 与 Δ245–373 在 245–314 段重叠，Δ31–147 与 Δ148–314 首尾相接。三者都仍能结合，在逻辑上至少有三种解释：存在多个独立位点；存在一个位于三段之外（例如 1–30 或 315–373 之外）的位点；截短导致蛋白部分折叠异常，反而暴露了新的结合面。"多个位点"只是其中一种，而且是最难验证的一种。文中没有做竞争实验（同时加入过量野生型是否削弱结合）、没有做定量（结合比例），也没有给出突变体的表达量与可溶性，无法排除表达不足造成的假阴性——虽然这里结果是阳性，但"仍结合"也可能来自残留的野生型背景。

### 体外翻译的 Cullin1 可能被裂解液中的内源蛋白桥接

Fig. 1D 用 "in vitro translated Cullin1" 与 GST-MAGE-C2 做 pull-down，结论是"MAGE-C2 binds Cullin1 directly"。兔网织红细胞裂解液中含有内源的 Rbx1、Skp1 与分子伴侣；若 MAGE-C2 与 Cullin1 之间存在由内源 Rbx1 桥接的间接结合，这条实验同样会给出阳性。要排除桥接，需要在裂解液中加高盐或去污剂、或先用 Rbx1 抗体耗竭，或者改用两个都在大肠杆菌中表达纯化的重组蛋白。文中对 Fig. 1C（GST-Rbx1 与纯化 MAGE-C2）给出了"直接"的较强证据，对 Fig. 1D 的"直接"则弱得多，两处却用了同样的措辞。

### 四到五个质粒同时转入一个细胞

Fig. 2A 的做法是 "HEK293T cells were transfected with expression constructs of FLAG-tagged Rbx1, Cullin1, and MAGE-C2, Fbw7-myc, and HA-Skp1"，一次五质粒；Fig. 2B 是 FLAG-Cullin1、HA-Skp1、GFP-MAGE-C2 加内源 Rbx1；Fig. 3 是 HA-Ub 加 GFP-MAGE-C2。多质粒共转时每个质粒的实际摄入量、表达量与化学计量都不可控，SCF 各亚基的过量表达本身就可能形成非生理的复合物。HEK293T 是 SV40 大 T 抗原转化的胚肾细胞，MAGE-C2 在其中本不表达，全部"相互作用"都在一个异源背景里建立。作者用 A375 与 SK-Mel-37 做了内源验证（Fig. 1E、1F、4A），这是加分项，但内源复合物的化学计量与功能后果仍未测。

### 与 Doyle 等的相反结论只用一句话带过

讨论写 "The previous report by Doyle JM et al. indicated that MAGE-C2 enhances p53 degradation by increasing the E3 ubiquitin ligase activity of Trim28. However, our present study indicates MAGE-C2 decreases the activity of SCF E3 ligase. Taken together, we speculate that MAGE-C2 may exert distinct regulation mode for different E3 ligases." 这是一个实质性的分歧：同一个蛋白对两类 RING 型 E3，一处增强、一处抑制。可能的解释包括 MAGE-C2 只结合特定 RING 亚型、结合后改变的是底物呈递而非催化、或两组实验的过表达水平不同。文中没有做任何一个能区分这些解释的实验（例如在同一细胞中同时测 TRIM28 与 SCF 的活性），"distinct regulation mode" 是给分歧起的名字，不是解释。

### 组织相关被用来支撑机制结论

Fig. 7 的结果是：32 例黑色素瘤中 21 例 MAGE-C2 阳性、31 例 cyclin E 可检出，MAGE-C2 阳性者的 cyclin E H-score 更高，两者正相关。Results 随后写 "These data indicate that accumulation of cyclin E in malignant melanoma cells may result from decreased degradation"。IHC 的相关无法区分"降解减少"与"转录增加"：cyclin E 的 mRNA 在肿瘤中同样常升高，而本文只在细胞系里做了 qRT-PCR（Supplementary Figure S4，报告"no significant changes"），没有在组织层面测 mRNA。用蛋白相关去支持一个降解机制，属于把两种测量层次混用。

### 表型与分子之间没有回补实验

若 cyclin E 的稳定是 MAGE-C2 促进增殖的原因，那么把 cyclin E 敲低应当能取消 MAGE-C2 的促增殖效应（上位性实验）。本文做了 Cullin1 敲低（Fig. 4C）看 cyclin E 水平，这是好设计；但没有做 cyclin E 敲低看增殖与周期，也没有做 cyclin E 过表达能否部分复制表型。缺这一步，"MAGE-C2 通过稳定 cyclin E 促进增殖"仍是两条并行观察，而不是一条被上位性检验过的通路。

### 无法核实（需补充材料）

是否存在结合缺陷型点突变体；Rbx1 敲低后 cyclin E 水平与增殖表型；体外重构泛素化实验；三个缺失突变体的表达量与可溶性；Fig. 1D 中网织红细胞裂解液的内源 Rbx1/Skp1 是否被耗竭；组织层面 cyclin E 的 mRNA；cyclin E 敲低的上位性实验；同一细胞中 TRIM28 与 SCF 活性的并行测定——正文与所据文本均未提供，本批判无法核实。

DeepSeek
