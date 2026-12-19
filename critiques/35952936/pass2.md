# 多种小鼠组织中 tRNA 转录组与翻译组的动态图谱（*Genomics, Proteomics & Bioinformatics*，2023）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2023；DOI: 10.1016/j.gpb.2022.07.006，PMC 正文 HTML）

## 第二遍：证据强度与结论边界

### "转录后调控"是排除法的产物，不是测量结果

全文的核心机制主张写在摘要最后一句："We therefore hypothesize that the tissue-specific expression of tRNAs might be due to post-transcriptional mechanisms."。讨论里展开为两条可能路径：氨酰化与修饰。这两条都没有在本研究中被测量——没有测氨酰化水平，没有测任何 tRNA 修饰（如 m1A、m2G、queuosine），没有测氨基酰-tRNA 合成酶的表达或活性，也没有测游离氨基酸浓度。支持这一主张的只有两条间接论据：其一是"there is no difference of RNAPIII binding on tRNA genes at the isoacceptor level among tissues"，而这句话引用的是他人的既往工作，本文没有做 RNAPIII 的 ChIP；其二是 isodecoder 层面的共表达（`Fig. 2E`）。用"转录层面没有差异"加"同一氨基酸的异构解码器共表达"推出"所以是转录后调控"，是一个排除法论证，逻辑上成立但证据上是空的。

### 否命题的强度超过了三个组织的承载能力

摘要写"We therefore hypothesize that the tissue-specific expression of tRNAs might be due to post-transcriptional mechanisms"，措辞是 hypothesis，尚可；但讨论里写"mammals are not likely to regulate tissue-specific translation of certain genes through regulating the compositions of tRNA pools"，这是一个关于哺乳动物整体的否定命题，而数据来自一个品系（CMV-Cre:RiboTag，C57BL/6 背景）、一个性别（成年雄性）、三个组织、每个组织两只小鼠。哺乳动物有数百种组织与发育阶段，未检测的组织里完全可能存在依赖 tRNA 池的翻译调控。文中另有一句自我限定："we cannot rule out that there may be a weak correlation to be revealed and more accurate detection methods need to be developed in the future"，这句是对的，但它与前面那个整体性否定命题并存，读者会记住后者。

### 心脏的例子说明方法可能测的是别的东西

`Fig. 5B` 显示"the tRNA pool of heart had the best adaptation with the HTGs of all tissues"。作者没有深究这个结果，但它其实提供了一条重要线索：心脏组织的 tRNA 池在 tAI 意义上最"通用"，可能因为心脏的 tRNA 池本身更接近全基因组的平均密码子使用，也可能因为心脏样本的 IP 效率或 RNA 完整性最好，导致其 tRNA 定量最接近真值。无论哪种解释，都指向同一个问题：三个组织的 tRNA 定量之间存在系统性的技术偏移，而 tAI 的跨组织比较把这个偏移当成了生物学差异。要排除这一点，需要 spike-in 对照（外源 tRNA 或合成 RNA）来校正每个样本的回收率，本文没有使用任何 spike-in。

### 细胞组成是贯穿全文的未控制变量

三个组织的细胞组成差别极大：睾丸以生殖细胞为主且包含大量处于减数分裂的细胞，心脏以心肌细胞为主，脑则是高度混合。tRNA 的合成与降解都与细胞周期、代谢状态、应激相关，不同细胞类型的 tRNA 池本来就不同。因此"组织间 tRNA 差异"最直接的解释是"细胞类型组成差异"，而不是"同一细胞类型在不同组织中的调控差异"。作者在脑的可重复性那句里触及了这个问题的边缘（"possibly reflecting the higher cell heterogeneity of the brain"），但没有把它作为解释框架，也没有用任何细胞组成的数据（如细胞类型特异 marker 的表达、流式分选或单细胞数据）来校正。相比之下，本文对 RiboTag 的 input 数据做了组织特异的基因表达分析（`Fig. 4D`），这些数据其实可以用来估计细胞组成，但作者没有把它们与 tRNA 数据联系起来。

### 同义密码子使用偏好的跨组织差异被低估了

`Fig. 4H` 写"the CVs of RSCU values among the three tissues based on the top 5% HTGs were still significantly higher than the CVs based on randomly sampled 5% genes, suggesting that codon usage biases of HTGs are truly differential among tissues"。这个比较的对照是"随机抽取 5% 的基因"，而随机基因集合的 RSCU 变异天然更小（样本量大、平均化强），因此"HTG 的 RSCU 变异更大"这一结论有很大一部分是取样规模造成的。正确的对照应当是"从每个组织中随机抽取同样数目（5%）的、翻译水平匹配的基因"，或者在同一批基因内部比较组织间的 RSCU。`Fig. 4G` 的原文也承认"we found moderate differences among the brain, heart, and testis"，与摘要中"tissue-specific"的口气并不一致。

### tsRNA 的相关性结果与主叙事方向相反

讨论末尾提到"Based on the expression of tsRNAs in the brain, heart, and testis examined by the PANDORA-seq and CPA-seq, we found the expression of tsRNAs was significantly and positively correlated with the expression of tRNAs in the same tissues and between different tissues"。注意最后半句：不仅组织内相关，跨组织也相关。如果 tRNA 的组织特异性表达是本文的核心发现，那么 tsRNA 与 tRNA 在跨组织层面同样高度相关，反而说明两者的变化是同步的全局现象，而不是组织特异的调控。作者由此写"tissue-specific expression of tRNA might be related to tsRNAs"，方向上是把相关当成了因果，且没有讨论跨组织正相关这一与主叙事相悖的观察。

### 一个品系、一种性别、一个年龄

方法写"Mice were maintained on a 12-h light/12-h dark cycle"，"All mouse tissue samples were isolated from adult male CMV-Cre:RiboTag mice"。没有给周龄、体重、禁食状态、取材时段。tRNA 的丰度对营养状态与昼夜节律都很敏感（文中自己在讨论里引用了氨基酸限制导致 tRNA 降解的文献），而取材时间若不统一，"组织差异"就可能掺入昼夜差异。三个组织的取材是否在同一时段完成、每只小鼠的三个组织是否同批处理，方法里没有交代。

### 结论的可检验推论没有被提出

一篇以"资源 + 机制假说"定位的论文，通常会给出可证伪的下一步：例如"若组织特异的 tRNA 差异源于修饰，则抑制某个修饰酶应使组织间差异消失"；或"若源于氨酰化，则游离氨基酸浓度的组织差异应与 tRNA 丰度差异相关"。本文讨论里提到了这些可能性，但没有把任何一条写成可检验的预测，也没有做哪怕一个初步的扰动实验（如用硼氢化钠或修饰酶抑制剂处理细胞）。这让"转录后调控"停留在解释层面，无法被后续工作直接检验。

DeepSeek
