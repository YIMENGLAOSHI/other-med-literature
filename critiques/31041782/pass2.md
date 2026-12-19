# PCGF6 作为转录激活因子经超级增强子依赖的染色质互作调控干细胞多能性（*Protein & cell*，2019）
证据基础：全文（*Protein & cell*，2019；DOI: 10.1007/s13238-019-0629-9，PMC 正文 HTML）

## 第二遍：推理链与判读标准

### 引言说 PCGF6 在启动子上，结果说只有 0.9% 的峰在启动子

Introduction 立论时写 "Previous studies show that PCGF6 is enriched in the promoters of pluripotency-associated genes like Oct4, Sox2, Nanog, Lin28 and Myc (Yang et al.,)"，随后的推论是 "Therefore, we hypothesized that PCGF6 activates the pluripotency factors through SEs"。而进入结果部分，同一批（Yang et al. 的）数据算出的分布却是 "A total of 34,539 peaks were identified, 70.3% of which were distributed in the intergenic regions, and only 0.9% in the promoter regions (Fig. 3A)"。0.9% 与"富集在 Oct4、Sox2、Nanog 的启动子上"是直接冲突的两个陈述，而且来自同一来源的数据。作者没有解释这个冲突，而是顺势把论证重心从启动子移到增强子：既然不在启动子，那就在 SE。问题在于，若前人的"启动子富集"结论在同一数据里不成立，那么本文用来定义活性区与抑制区的参照标准（"defined as active (K4me3) regions... according to Yang et al,"）是否可靠，就需要重新评估。文中的处理方式是让旧结论留在引言里当铺垫、让新数字进入结果里当发现，两者之间没有一句交代。

### "最靠近 SE 的基因"被直接当作 SE 的靶基因

Fig. 3F 的图注写 "Relative expression of SE-associated genes in Pcgf6-depleted group compared with empty vector group. The genes that closest to SEs were selected."。也就是说，"SE 相关基因"的操作定义是"离 SE 最近的那个基因"。这是增强子—靶基因指派里最粗的一种做法，而本文的结论恰恰要依赖它："Pcgf6 knockdown downregulated most SE-associated genes while a few were upregulated (Fig. 3F), further underscoring that PCGF6 regulates pluripotency via an SE-related pathway."。最近的基因不一定是被调控的基因：SE 常跨越数十至数百 kb，可跳过近端基因作用于远端启动子，PCGF6 的 SE 尤其如此——本文自己也承认 SE 通过三维互作作用于远端启动子（Ccnd3、Agtrap、Tmem216、Tfe3 四例都被描述为"distal"）。同一篇文章里，机制部分用的是"远距离"，统计部分用的是"最近距离"，两套指派规则并存，而结论把两者的结果合并使用。

### 敲低一个"激活因子"，上调的基因反而更多

RNA-seq 的结果是 "a total of 1197 genes were significantly downregulated while 1562 genes were significantly upregulated in Pcgf6 knockdown cells"。若 PCGF6 主要是转录激活因子，敲低后下调基因应占多数；实际是上调多出 365 个。正文对这一点的处理只有一句："a majority of pluripotency associated genes like Oct4 and Klf4 were downregulated, whereas the upregulated genes cover a portion of genes involved in development, such as Gcm1, Gata3 and Hand1 (trophectoderm), Hoxb4, Cd34 and T (mesoderm), Pax3, Nestin and Sox11 (ectoderm), and Gata6 and Sox17 (endoderm)"。这实际上是在说：上调的基因是分化标志物，因为细胞在分化。但这个解释同时削弱了本文的因果主张——如果敲低 5 天后细胞已经大规模分化，那么所有"下调"的基因都可能只是分化状态的伴随变化，而不是 PCGF6 直接激活的靶基因。区分这两种解释需要一个时间序列（敲低后 24、48、72 小时的表达谱），本文只有终点。

### 互作只在 293T 里、只用一个方向的过表达蛋白做过

Fig. 4G 的图注写 "Validation of physical associations of PCGF6 and OCT4 in 293T cells by co-immunoprecipitation."，方法节写 "Cell extracts were prepared from 293T cells. Exogenous PCGF6 was immunoprecipitated with 7.5 µL streptavidin agaroses (Novex by Lifetechnologies, 15942-050) for each sample, and co-immunoprecipitated PCGF6 was identified by Western blot with a Streptavidin-HRP (GE Healthcare Life sciences Amersham, RPN1231), OCT4 antibody (Santa Cruz, sc5279), FLAG antibody (Sigma, F1804)."。三处缺口。第一，体系是 293T 而不是 mESC，两个蛋白都是外源过表达的，过表达可以产生非生理的聚集。第二，沉淀方向只有一个（拉 PCGF6、看 OCT4），没有反向（拉 OCT4、看 PCGF6），单向结果无法排除"OCT4 抗体识别的是复合物中的其他组分"。第三，方法里没有任何核酸酶处理，而 PCGF6 与 OCT4 都是染色质结合蛋白，同在 SE 上结合时会被 DNA 桥接。这三点合起来，"physical interaction" 只能读作"在过表达体系里可以共沉淀"。

### 只结合一部分 SE，却影响大多数 SE 相关基因

Discussion 里有一句很诚实也很有杀伤力的自陈："Although PCGF6 is enriched in only a subset of SEs, Pcgf6 knockdown downregulated a majority of SE-associated genes, including Oct4."。这句话与全文主线存在张力：若 PCGF6 只占据一部分 SE，而敲低却让多数 SE 相关基因（包括本文反复引为核心证据的 Oct4）下降，那么这些下降更可能来自间接效应——PCGF6 缺失导致细胞状态改变，进而全局影响 SE 活性。作者随后的处理是把间接性写成可能性："it is possible that the downstream genes activated by PCGF6 are probably co-binding with other pluripotency factors other than OCT4"，然后转入对 TrxG 的推测。这一段的写法是"承认—转移"，承认了事实，却没有据此收紧结论，标题仍是 "via super-enhancer dependent chromatin interactions"。

### 过表达两个细胞周期基因，把多能性基因也拉了回来

最后一节的救援实验是："we overexpressed Ccnd3 and Polr3gl in the Pcgf6-depleted cells (Fig. S5C), and found that the proliferation rate was restored (Fig. S5D), as were the expression of pluripotency genes like Rest, Tfcp2l1, Zfp281, Oct4, Lin28a and Esrrb (Fig. S5E)"。这个结果的含义比作者写的要复杂：如果只补两个细胞周期基因就能恢复六个多能性基因的表达，那么 PCGF6 对多能性的作用很可能是经由增殖速率间接实现的，而不是经由 SE 上的转录激活直接实现的。作者把它当作正向验证（"To further validate our results"），实际上它提供了一个竞争解释。而且该实验的全部数据在补充图 S5C–S5E，正文没有给出过表达倍数、没有空载体过表达对照、也没有说明这六个基因的恢复程度是部分还是完全。对于一篇要论证"直接激活"的论文，这个实验的设计与解读方向都需要重新考虑。

### eRNA 的测量在敲低 5 天后进行

Fig. 3L 的图注是 "eRNA expression of Oct4, Sox2 and Nanog SEs after 5 days of Pcgf6 knockdown. Data are presented as mean ± SEM (n = 3)"。"5 天"这个时间点对 eRNA 这类半衰期以分钟计的分子太晚：eRNA 反映的是当下的转录活动，而 5 天的敲低足以让细胞进入分化程序，Oct4、Sox2、Nanog 三个 SE 的 eRNA 下降完全可以是细胞不再维持多能状态的結果，而不是 PCGF6 直接调控增强子转录。要支持后者，需要在敲低后数小时内测 eRNA，并证明它先于 mRNA 变化。文中没有时间序列，也没有说明 eRNA 引物是否跨越 SE 内的转录起始位点、是否做过链特异性验证。

### 无法核实（需补充材料）

SE 与靶基因的指派规则（是否只用最近基因）；Fig. 3F 所用 SE 数目与基因数；上调 1562 个基因中分化标志物所占比例；293T 共沉淀是否加核酸酶、是否有反向 IP；过表达救援实验的过表达倍数与空载体对照；eRNA 引物序列与链方向；敲低后早期时间点的表达数据——正文与可见图注均未提供，本批判无法核实。

DeepSeek
