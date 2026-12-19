# 克罗恩病肠系膜脂肪组织中的菌群促进小鼠结肠炎（*Microbiome*，2021）
证据基础：全文（*Microbiome*，2021；DOI: 10.1186/s40168-021-01178-8，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 细菌是经口灌胃给小鼠的，标题却说"肠系膜脂肪组织中的菌群"

标题是「Microbiota in mesenteric adipose tissue from Crohn's disease promote colitis in mice」，读起来是"住在肠系膜脂肪里的菌群在局部发挥作用、引起结肠炎"。但全部在体实验的给药途径是「orally gavaged with pathobionts (1×10⁹ CFU/dose)」，即菌是从口腔进入肠腔的。这就带来一个方向问题：实验证明的是"这些菌一旦位于肠腔，就具有致结肠炎的能力"，而不是"这些菌在肠系膜脂肪内引起炎症"。作者自己的模型是循环的——A. pulmonis 破坏黏液层（Figure 5a、b），使细菌更易转位进入 mAT（Figure 5c），mAT 中的细菌又被分离出来、再灌胃给小鼠、再致结肠炎。这个循环在逻辑上自洽，但它没有一步直接检验"mAT 内的细菌是否在 mAT 局部引发炎症"（例如向 mAT 内注射、或用 mAT 条件培养基处理脂肪组织外植体）。讨论中写「translocated A. pulmonis into mAT exhibited an ability to induce experimental colitis」，把"从 mAT 分离出来"与"在 mAT 中起作用"两件事合并了。

### 总菌量在 CD 中更高，这让"特定菌群特征"的解释变得不确定

结果有一句常被略读的话：「the total bacterial DNA was also higher in mAT from CD patients than those from non-CD controls (p = 0.0591)」。16S 组成分析给出的是相对丰度，当总载量不同时，"某个科的比例升高"与"某个科的绝对数量升高"是两件事：若 CD 的 mAT 总菌量更高，那么即使某一科的绝对量不变，其在相对丰度中的占比也会因其他菌的变化而变化。本文的主结论之一是「a unique microbial signature in mAT from CD patients」，而这一"特征"在总载量存在差异（虽然 p=0.0591 未达显著，但方向明确）的前提下，无法区分"组成改变"与"载量放大"。作者对 A. pulmonis 做了绝对定量（qPCR），这一点做得好；但对整个群落的组成学结论仍停留在相对丰度，且没有在模型中以总菌量作协变量。

### FISH 探针的特异性没有被验证，而样本里就有同科的另一个种

Figure 5d 的 FISH 用「A. pulmonis-specific probes」与广谱 EUB338 共染，正文没有给出探针序列、靶位点、甲酰胺浓度与阳性/阴性对照。这一点在本文的语境下尤其要紧：作者从同一批 mAT 里还分离出了 Achromobacter deleyi（同属）与 Ochrobactrum anthropi（同科 Brucellaceae 的近缘属），而 Achromobacter 属内多个种的 16S 序列同源性很高。若探针只经过"与数据库比对未见同源"这一层验证，而没有用本文自己分离的 A. deleyi 做湿实验排除，那么绿色信号就可能包含 A. deleyi。这直接关系到"CD 患者 mAT 中 A. pulmonis 更多"这一结论的特异性。方法里写「under sterile conditions visualize and quantify」这句本身也有语病，且没有说明每例切片计数了多少视野、由几人盲法判读。

### 对照的 mAT 不是增生脂肪，"菌群差异"可能只是"脂肪增生"的伴随现象

作者在局限性里写：「the inclusion of non-hyperplastic mAT from patients with CD would be needed to definitely support our conclusion」。这句话点出了本文最根本的混杂：CD 组的 mAT 取自「the hyperplastic mesenterium of the terminal ileum」，对照组的 mAT 取自「the terminal ileum」但并非增生组织。也就是说，两组除了"是否有 CD"之外，还系统性地差了"脂肪是否增生"这一变量。爬行脂肪（creeping fat）本身伴随脂肪细胞肥大、血管新生、免疫细胞浸润与纤维化，这些改变都会影响局部菌群的定植与检出。因此，"CD 的 mAT 有独特菌群"与"增生的 mAT 有独特菌群"在本文中不可分。作者用 Limberg 评分做了相关性分析（Figure S5b），发现 Limberg 评分对三个组学数据集都有显著解释力——这恰恰提示"脂肪增生程度"是一个与诊断高度共线的变量，而不是一个被排除的混杂。

### 共生对照菌的选择与单菌定植的生理相关性

在体实验用「Escherichia fergusonii, isolated from SPF wide-type C57BL/6J mice」作为共生对照，依据是「has been demonstrated to be not virulent in a mouse model」。这个选择是合理的，但它只能说明"不是所有肠杆菌都致结肠炎"，不能说明"5-mix 的致病性来自其特定成员而非一般性的高剂量单菌定植"。所有小鼠先经四天广谱抗生素鸡尾酒处理，再每日灌胃 10⁹ CFU，这是一种极端的人工单菌/寡菌定植状态，与人类 CD 中多菌共存、厌氧菌占优的肠腔环境差得很远。作者没有用无菌小鼠做平行验证，也没有做低剂量（如 10⁶–10⁷ CFU）的剂量—反应，因此"5-mix 加剧结肠炎"这一结论的强度依赖于一个特定的人工定植方案。这一点在讨论中没有被提及。

### 无法核实（需补充材料）

mAT 内局部给菌或 mAT 外植体实验（未做）；总菌量作为协变量的群落分析；FISH 探针序列、甲酰胺浓度与对 A. deleyi 的湿实验排除；每例切片的视野数与判读盲法；非增生 mAT 对照组的比较；无菌小鼠验证与剂量—反应；单菌在体内的逐一测试（仅做了体外）；爬行脂肪程度（Limberg 评分）与菌群特征的偏相关分析。以上正文与图注均未提供，本批判无法核实。

DeepSeek
