# KAT7 巴豆酰化与乙酰化的竞争性拮抗影响前中心粒形成与结直肠肿瘤发生（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-57546-7）

## 第二遍：证据强度、偏倚与结论边界

### K432R 模拟的不是"巴豆酰化状态"，而是"没有修饰的状态"

作者自己写明用途："we employed the K432R mutation to represent the status of low KAT7 HAT activity"。问题在于 K432R 把赖氨酸换成精氨酸，这个位点从此既不能乙酰化也不能巴豆酰化。而全文要证明的命题是"K432 被巴豆酰化取代乙酰化，从而使 HAT 活性下降"——被模拟的状态应当是"该位点带巴豆酰基"，K432R 模拟的却是"该位点什么都不带"。Fig. 3i 恰好暴露了这一点：单独转染 K432R 就已经 "H3K14 and H4K5/8 acetylation was significantly reduced ... compared with the Myc-KAT7-WT transfected group"，说明 K432 的乙酰化本身是活性所必需，不需要引入巴豆酰化就能解释活性下降。此后 Fig. 6j、Fig. 7k–o、Fig. 8d–i、Fig. 8j–n 全部以 K432R 代表"低 HAT 活性"，于是这些实验实际检验的是"K432 失去修饰→活性降低→表型改变"，而不是"巴豆酰化竞争乙酰化→活性降低→表型改变"。两者在逻辑上并不等价，前者不需要 hMOF、不需要 crotonyl-CoA、也不需要"竞争"这个概念。

### "竞争性拮抗"从未被直接测量

支持竞争的实验是：依托泊苷处理后泛巴豆酰化信号升高、泛乙酰化信号降低（Fig. 2h、2i），两者在同一膜上呈镜像。这是同一蛋白上两类修饰总量的负相关，不是同一残基上的互斥占位。要证明竞争，至少需要三项之一：位点特异抗体显示同一 K432 上两种修饰此消彼长（作者已声明做不出抗体）、质谱定量同一位点的两种修饰化学计量、或在体外重构体系中让 hMOF 与 HDAC2 同时作用于同一底物并观察产物比例。第三项其实可行——本文已建立体外巴豆酰化（Fig. 4d）与体外去乙酰化（Fig. 5e）两个体系，却没有把它们合并成一个竞争实验。此外，NaCr 处理（20 mM，12 h）同样引起修饰镜像变化（Fig. 2j），而 NaCr 是直接抬高细胞内巴豆酰辅酶 A 的化学处理，与"DNA 损伤"无关，这一条其实比依托泊苷更接近机制，但作者只用它做了修饰与 HAT 活性测定，没有做中心粒表型。

### 中心粒表型只在一种基因毒药物下观察过

Fig. 7a、7b 的全部依据是 "HCT116 cells were treated with or without etoposide (40 μM, 8 h)"，得到 "approximately 42.1% of HCT116 cells treated with etoposide exhibited either none or only one centriole"。依托泊苷是拓扑异构酶 II 抑制剂，它通过 DNA 损伤反应引起细胞周期阻滞，而中心粒复制与细胞周期进程耦合——G2 阻滞本身就会减少中心粒复制。因此"中心粒数减少"这一表型无法区分"KAT7 巴豆酰化升高所致"与"依托泊苷阻断细胞周期所致"。作者没有测细胞周期分布，没有用非基因毒的方式（如 NaCr、或直接表达巴豆酰化的 KAT7 模拟物）复制该表型，也没有做"依托泊苷 + KAT7 敲低/回补"的析因设计。KAT7 敲低与 K432R 转染各自都降低中心粒数（Fig. 7c、7d），这支持 KAT7 参与，但仍不能把依托泊苷那一支的效应归因于修饰。

### TCGA 与自有队列给出了相反的 KAT7 表达结论，作者并列陈述而不解释

Results 第一段写 "there is no significant difference observed in KAT7 expression in colorectal cancer tissues and adjacent normal tissues, and its expression levels did not exhibit any correlation with the prognosis of CRC patients (Fig. 1a, d)"。紧接着用自有的 153 对样本写 "We found that KAT7 expression was higher in CRC tumor tissue compared to matched adjacent normal tissue (Fig. 1f)"，而 "Kaplan-Meier analysis showed no correlation between the KAT7 expression and overall survival among CRC patients (Fig. 1g)"。也就是说，公共转录组数据说"无差异"，自有蛋白数据说"肿瘤更高"；两套数据在"与预后无关"这一点上一致。这两句之间没有任何调和：抗体特异性、癌旁组织中正常上皮与间质的比例、TCGA 的 RNA 与本文的蛋白不是同一个测量层次、队列的种族与分期构成，全都没有讨论。对一篇以"KAT7 在 CRC 中作用不明"为出发点的论文，这是它首先要处理的自相矛盾。

### 预后关联分组由"肿瘤与癌旁的比值"定义，跨患者不可比

Fig. 1 图注写 "A high level of modification was defined when the relative gray value of modification in CRC tissue exceeded than that in adjacent normal tissue, and vice versa"。这是一个完全个体内的二分法：只要肿瘤比自己的癌旁高一点就算 "high"，低一点就算 "low"。两名绝对修饰水平相差数倍的患者，可能一个被判 high、一个被判 low，仅因为各自癌旁的基线不同。免疫印迹本身没有跨膜校准品、没有内参蛋白的跨样本归一化说明（只写相对 KAT7 灰值），批间差异会直接进入分组。在这种分组上做 log-rank，得到的生存差异更可能反映样本处理批次与个体内比值的技术噪声，而不是生物学剂量。加之没有多变量校正（分期、年龄、MSI、辅助化疗），"KAT7 crotonylation and acetylation are associated with the prognosis" 只能算一个待验证的观察。

### 作者自陈的模型漏洞，正好落在机制的关键一步

讨论中有一段非常直接的自我批评："we speculated that hMOF might mainly play its HCT activity on KAT7 crotonylation instead of its HAT activity on KAT7 acetylation after etoposide treatment ... the mechanism by which hMOF exerts its HCT activity under the condition of losing its HAT activity after etoposide treatment is still not fully elucidated in our study. This is a weak point of our model"。这段话的分量比它看起来重：全文的前提是"乙酰化减少、巴豆酰化增加"，而负责乙酰化的酶（hMOF 自身对 KAT7 的 HAT 活性）在依托泊苷后也被抑制，负责巴豆酰化的却是同一个酶。一个酶在同一时间对同一底物从 HAT 转为 HCT，需要酰基辅酶 A 的竞争性占位来解释，而全文对这一点的唯一支撑是一次分子对接——比较野生型 hMOF（PDB 5WCI）与 K274 突变体（PDB 5J8F）对巴豆酰辅酶 A 的结合能"no significant difference"。用两套不同晶体结构做结合能比较，差异同时包含突变效应与结构/构象/配体处理差异，这个比较本身不能支撑"K274 不影响 HCT 活性"。

### 从细胞表型到"肿瘤发生"之间隔着替代终点

支持"tumorigenesis"的证据是：CCK-8 增殖（Fig. 8a、8d、8g）、克隆形成（8b、8c、8e、8f、8h、8i）、皮下异种移植的瘤重与瘤体积（8j–8n）。三者都是增殖类替代终点。全文没有原位模型、没有转移实验（Transwell 只在补充图 9 用于侵袭）、没有正常结肠上皮细胞的对照毒性、没有 WM-3835 的体内给药与药代数据。摘要却写 "plays an important role in colorectal tumorigenesis"，讨论写 "may serve as a potential target for CRC therapy"。在只测到"细胞长得慢、皮下瘤小"的情况下，"肿瘤发生"与"治疗靶点"这两个词都需要加限定。

### 无法核实（需补充材料）

依托泊苷处理后的细胞周期分布；NaCr 处理下的中心粒计数；体外竞争实验（hMOF + HDAC2 同时作用于 KAT7）；K432 位点两种修饰的质谱定量；TCGA 与自有 WB 结果差异的调和分析；74 对样本的随访时长与事件数；多变量 Cox 结果；正常结肠上皮细胞的 WM-3835 毒性；体内给药与药代数据；异种移植的随机化与测量盲法——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
