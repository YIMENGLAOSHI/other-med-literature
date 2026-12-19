# 建立 MAGEC2 敲除细胞系并研究其在肿瘤细胞中的功能（Cancer Science，年份未标注）
证据基础：全文（Cancer Science，年份未标注；DOI: 10.1111/cas.13082）

## 第二遍：因果归属与结论的分量

### 没有回补，敲除表型就无法与克隆背景分开
七个 KO 克隆来自四个 sgRNA，这本来是对脱靶质疑的最好回答：四个独立编辑事件给出同一表型，脱靶的可能性很低。可本文的功能实验只用了 KO1 与 KO4 两个克隆（凋亡），移植用了 KO1、KO2、KO4，且没有任何一个克隆被回补 MAGEC2。CRISPR 单克隆在长期培养中会发生转录与代谢漂移，A375 又是核型高度异常的细胞；缺回补，"凋亡增敏"与"移植瘤变小"仍可能是某一克隆的偶然属性。作者在讨论里以"one clone showed three indels, which is consistent with the chromosome abnormalities in A375 melanoma cells"来解释多编辑事件，这句话同时承认了克隆间遗传背景的差异，却没有回头处理它对表型解释的影响。

### 与既往文献的冲突被轻描淡写
讨论写"transfection of MAGEC2 siRNA in 375 cells was insufficient to trigger cell apoptosis. Our result is inconsistent with a previous report."这一句很关键：在不用 CHX 的条件下，作者自己没能重复出 MAGEC2 抑制促凋亡的报道。也就是说，本文的凋亡表型是条件依赖的（需 CHX 协同），而摘要写成"MAGEC2 deletion promotes TNF-α/CHX-evoked apoptosis"是准确的，讨论却把它抬成"MAGEC2 might play a role in resistance to TNF-α-induced apoptosis"。两种措辞的强度差一个量级。

### 蛋白组学的"发现"与验证是同一次挑选
流程是先做 IPA，看到"apoptosis signaling"是上调最显著的通路，再从 229 个差异蛋白里挑出 HTRA2、BID、SERPINB2 做 Western 验证，随后用 TNF/CHX 做功能实验。问题在于：IPA 的通路富集与后续验证来自同一份数据，验证只能证明"Western 与 iTRAQ 方向一致"，不能证明"这条通路是被 MAGEC2 特异调控的"。真正独立的验证应当来自另一批样本或另一种方法（如蛋白组学之外的转录本、或在回补细胞中看方向是否逆转），本文没有。

### 移植瘤的 64% 说明了什么
从 1×10⁵ 个细胞皮下接种到 1400 mm³ 终止，KO 组体积比 WT 小 64%。这支持"MAGEC2 缺失降低体内成瘤能力"，但不足以支持"促进肿瘤发展"这一更宽的命题：没有转移评估、没有生存分析、没有原位模型、没有免疫健全宿主的对照（NOD/SCID 缺 T/B/NK，无法评估免疫相关效应，而 MAGEC2 本身是癌睾抗原，免疫原性正是它作为疫苗靶点的基础）。用免疫缺陷鼠研究一个癌睾抗原的成瘤性，恰好绕过了它最相关的生物学。

### RhoA 通路的下调是一个未兑现的预测
IPA 把"regulation of actin-based motility by Rho"列为下调最显著的通路，讨论也据此推测 MAGEC2 参与迁移与转移。可全文没有做一次迁移、侵袭或 RhoA 活性（GTP-RhoA pull-down）实验。一个由自己的数据提出的、成本不高的可检验预测被留在了讨论里，这削弱了"通路分析有生物学意义"的说服力。

### 从一株细胞到一个癌睾抗原的功能
A375 是 BRAF V600E 的皮肤黑色素瘤细胞。MAGEC2 在肝细胞癌、肺癌、前列腺癌中也有表达，本文没有在第二株 MAGEC2 阳性细胞里做敲除（Hs 695T 只做了敲低，且只测凋亡）。因此"MAGEC2 在肿瘤细胞中的功能"这一标题，实际覆盖的是"A375 中的功能"。作者提供的是细胞模型（标题里的 establishment），这一点在摘要里说清楚了，标题则略有扩张。

### 可以站住的那部分
把本文读作"一套 MAGEC2 敲除细胞系，加上一份提示凋亡与 RhoA 通路变化的定量蛋白组清单"，是恰当的。七个克隆、两种抗体验证、MAGEC3/MAGEA1/MAGEA6 未受影响的对照、以及 TNF/CHX 表型在两个独立体系（A375 敲除与 Hs 695T 敲低）中一致，这些构成了可用的资源型贡献。把它读作"MAGEC2 促进肿瘤发展的分子通路"，则缺回补、缺独立验证、缺免疫健全模型。

DeepSeek
