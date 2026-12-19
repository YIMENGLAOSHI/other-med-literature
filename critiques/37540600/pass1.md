# TCF-1 调控不同组织中淋巴组织诱导细胞的函数而非发育（*Cell Reports*，2023）
证据基础：全文（*Cell Reports*，2023；DOI: 10.1016/j.celrep.2023.112924）

## 第一遍：设计与统计

### 单细胞两组的细胞数相差近四倍

Results 写 "We pooled scRNA-seq data from 9,049 WT and 2,280 Tcf7fl/flVavCre rChILPs"，随后用 UMAP 把两组细胞聚成八个簇。四比一的细胞数差意味着聚类结构主要由野生型细胞决定：稀有簇能否被检出、簇边界画在哪里，都偏向细胞多的一方。敲除组只有 2,280 个细胞，却被用来判断"哪些簇在敲除后消失"。文中没有说明每组各用几只小鼠、是否有生物学重复、是否做过降采样（downsampling）或按样本分层的整合。以合并后的细胞做聚类，再把"消失"读成"该 progenitor 缺失"，前提是两组的抽样深度与细胞存活率相近，这一点未给。

### 用 TCF7 表达定义的簇反过来证明 TCF-1 在 GATA3 上游

Discussion 写 "we identified the cluster 2 (TCF7hiGATA3low) as the earlier ILCPs ... The fact that both the TCF7hiGATA3low and TCF7hiGATA3hi populations are missing in TCF-1-deficient mice is consistent with the notion that TCF-1 acts upstream of GATA3"。问题在于：簇 2 的命名本身就用了 TCF7 表达，敲除小鼠的细胞不表达 TCF7，自然落不进 "TCF7hi" 簇。于是"该簇在敲除后消失"部分是同义反复，不能作为 TCF-1 位于 GATA3 上游的独立证据。要支撑层级关系，需要在不依赖 TCF7 表达的坐标里（例如按 GATA3 与 ILCP 表面标志分选）比较两组，或做 GATA3 回补。

### 全篇只有一种检验，n 低至 3

QUANTIFICATION AND STATISTICAL ANALYSIS 只有一句："Samples were compared with Prism 7 software (GraphPad) by a two-tailed unpaired Student's t-test"，随后是星号图例。PP、mLN、siLP 三组织并列比较（Fig. 5B、5C）、多基因型并列比较（Fig. 6A–6E）都用两两 t 检验，没有方差分析，也没有多重比较校正。Fig. 5E 的 LT 定量为 "n = 3"，Fig. 7E 的 LTβR 激动剂拯救实验为 "n = 4–5"，这些是支撑"TCF-1 调控 Lta"与"LT 信号可部分拯救"的关键面板，样本量却最小。文中没有样本量依据，也没有说明 PP 计数是否盲法。

### 符号单位在"小鼠"与"胎儿"之间混用

Fig. 5H 图注写 "Each symbol represents an individual mouse and/or embryo"，同一面板里既有成年小鼠又有 E16.5 胎儿。胎儿来自不同孕鼠，同一窝的多枚胎儿彼此不独立（窝别效应），把它们与成年小鼠混在一个 t 检验里，既高估了自由度，也让"胎儿期 LTi 减少"这一结论的精度被夸大。Figure 3E 的胎儿肠道 LTi 为 n = 10–15，Figure 3B 的 PP 计数为 n = 15–16（全文最大样本），两处都存在窝别聚集。

### VavCre 的删除范围使 IgA 表型无法归因

VavCre 在造血干细胞阶段删除 Tcf7，T 细胞、B 细胞与全部 ILC 都缺 TCF-1。因此 Fig. 4A–4C 中幼鼠 siLP 浆细胞减少、粪便与血清 IgA 下降，不能单独归给 LTi。作者在正文承认 "we cannot rule out the possibility that TCF-1 deficiency in T cells in these young mice may also contribute"，随后用"8 周龄小鼠 IgA 正常"来反驳，但 8 周龄时 PP 缺陷已存在，IgA 却恢复，这更像说明 IgA 水平受代偿通路（ILF）影响，而不是排除 T 细胞贡献。要分离，需要 LTi 特异性删除（RorcCre 已有，但未做 IgA 面板）。

### 两套条件敲除模型的表型强度不一致

Discussion 与 Limitations 都提到：Tcf7fl/flVavCre 的 PP 缺陷比 germline KO 更严重，且这一差异"可能由动物设施不同造成"，但作者没有在同一设施内直接比较两种模型。若条件敲除（删除较晚、范围较窄）反而表型更重，那么"TCF-1 剂量"这一解释就站不住，环境（菌群、饲养）成为未控制的变量。本文所有 PP 数目比较都在不同设施、不同批次的小鼠间进行，缺少同批对照。

### 机制实验的输入与判读

Bulk RNA-seq 的 Methods 写 "Total RNA from 3K sorted cells was extracted"、"Total RNAs from 1K cells were reverse transcribed and pre-amplified"，但未说明每个样本混合了几只小鼠、是否有生物学重复；1K 细胞的输入量下，扩增偏差会主导差异表达。ChIC-seq 部分，作者自述在 Lta 启动子附近看到 "a modest TCF-1 binding"，而 DNase-seq 未显示该区域染色质开放性改变；"modest"结合"无开放性变化"，更接近阴性结果，却被写进"TCF-1 可能直接调控 Lta"的机制叙述。GATA3 只有表达量相关与结合峰，没有回补实验。

### 无法核实

每组小鼠的确切只数与窝别构成；scRNA-seq 的样本数与整合方式；Bulk RNA-seq 每样本的混合小鼠数；ChIC-seq 的峰调用阈值与背景模型；PP 计数的盲法；CreERT2 在 PP LTi 中的删除效率——以上均无法从文本核实。

DeepSeek
