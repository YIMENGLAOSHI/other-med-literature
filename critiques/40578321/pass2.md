# clusIBD：面向低质量样本、基于非定相基因型数据的稳健 IBD 片段检测（*Genomics, Proteomics & Bioinformatics*，2025）
证据基础：全文（*Genomics, Proteomics & Bioinformatics*，2025；DOI: 10.1093/gpbjnl/qzaf055，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「outperforms」只在错误率偏高的一小段区间成立，而摘要没有写这个前提

摘要的原句是「The results show that clusIBD outperforms these existing tools and could be used for kinship inference in fields such as ancient DNA analysis and criminal investigation」。把结果节摊开看，这个「outperforms」至少有四处不成立：错误率为 0 时四法「performed similarly」；对短于 7 Mb 的片段，clusIBD「performed similarly to IBIS and TRUFFLE but worse than IBDseq」；按长度加权的 len.accuracy，「IBDseq performed the best」；计算时间上，clusIBD「was faster than IBDseq but slower than IBIS and TRUFFLE」，IBIS 处理 100 份样本只要约 2 秒，clusIBD 要 47 秒。

真正的优势区间是错误率 1 % 到 10 %：5 % 时 clusIBD 能召回约 85 % 的 10 Mb 片段，其余三法「all less than 10%」。这个区间恰好是本文选定的战场，也确实有意义——法医物证与古 DNA 的错误率正在这里。但「outperforms」是一个全域论断，而证据只是局部的。更值得注意的是同一份数据里的反向证据：作者为了公平，把所有方法在 7 Mb 以下的片段一律剔除，理由是短片段假阳性高。这一刀切掉的正是远亲检测的主战场：作者自己报告，那九对被判为无关的第七级关系里，有六对在 1 号染色体上检出了 16–22 Mb 的长片段（「a long IBD segment of 16–22 Mb was identified on chromosome 1 for six of these nine pairs」）。16–22 Mb 距离 7 Mb 的门槛只有两三倍余量，而在错误率升高、覆盖度下降时，同一段共享片段被碎片化成若干短段是常态——剔除短片段再宣布能测七级亲缘，等于先移除了最难的那部分证据，再对剩下的部分下结论。

### 古 DNA 的三个数字命运不同，摘要只取了最不利于自己的那一个的对立面

古 DNA 一节给出的核心数字有三个：默认窗宽（150 个 SNP）下与 Fowler 等重建谱系的一致率是 0.50 %；把窗宽提到 500 个 SNP 后升到 14.07 %；再叠加 GLIMPSE 做定相与填充后升到 65.71 %。摘要与结论采用的是哪个？结论写「can robustly detect IBD segments from materials containing DNA of varying quality and quantity」，并把它与「ancient DNA analysis」直接绑定。

问题在于 65.71 % 不是 clusIBD 单独的成绩，而是「GLIMPSE + clusIBD」的成绩，作者自己在讨论里也写「we applied GLIMPSE + clusIBD to analyze the 35 ancient DNA samples ... rising from the initial 0.50% to 65.71%」。一旦引入定相，样本就不再是「unphased」，而这正是本文标题与摘要反复强调的立足点——「using unphased genetic data」。用一条依赖参考面板与定相的工具链取得的好成绩，去支撑「无需定相也能处理古 DNA」的主张，是把自己的前提悄悄换掉了。单看 clusIBD 在古 DNA 上的独立表现，0.50 % 到 14.07 % 的一致率意味着三十份样本里绝大多数亲缘关系被判错，这个事实在摘要中完全不可见。

与此并列的还有一处样本数不一致：方法节写「the final set consisted of 30 individuals genotyped at 361,399 SNPs」，讨论节却写「we applied GLIMPSE + clusIBD to analyze the 35 ancient DNA samples」。30 与 35 之间差的正是被过滤掉的个体与 SC5m，但后者在结果节被明确移除，讨论节又把它算回来了，读者无法判断 65.71 % 是在哪个集合上算的。

### 从四对第七级推断推出新石器时代埋葬习俗，这一步跨得太远

结果节末尾的推论是本文传播力最强的部分：「four pairs that were once recognized as unrelated in the study by Fowler et al. were inferred by clusIBD as seventh-degree relationships」，其中 NE4m 与三名家庭成员共享 30 Mb 以上的片段，NC10m 与两名成员共享长片段；随后作者写「Considering that the burial of a nonpaternal male in the tomb was rare, we speculated that NE4m was a distant relative of NC1m」，最后收束为「we may conclude that it was rare in this period for kinship to include social ties independent of biological relatedness」。

四对第七级推断，两次「speculated」，一次「may conclude」，支撑的却是一个关于史前社会结构的普遍性判断。且不论七级亲缘在本文自己的低质量数据集里召回率为 0 %（「the nine pairs of seventh-degree relationships were all incorrectly assigned as unrelated」），即便这四对为真，其信息量也只是「两名此前被视为无亲缘的男性可能与核心家庭有远亲关系」，无法支撑「这一时期以生物亲缘而非社会关系组织埋葬」这种文明史级别的结论。作者还加了一句「Since only three males in the grave were unrelated to the family」——把「被判为无关」直接等同于「确实无关」，而方法在七级上的假阴性率恰恰是最高的。用假阴性率高企的方法去论证「剩下的三个确实无关」，是循环论证。

### 模拟体系里的 IBD 是注入的单一段，与真实数据的多段叠加结构不是一回事

「Simulated data」一节的做法是：「we randomly selected a pair of individuals and a region of varying size, and then a segment from one individual was injected into the same positions of another individual」。这样造出的样本对，基因组上恰好一段 IBD1 加其余非 IBD，Rohg 分布必然是干净的双峰，KDE 的谷底清晰可辨，阈值几乎不用猜。

真实数据不是这样。一个多代家系里，任意两人可能同时共享若干段 IBD1 与若干段 IBD2，还夹着人群结构造成的长程连锁不平衡；近亲婚配的家系更是如此。作者自己在解释 IBDseq 失效时写了「all the samples in this dataset were related to each other」，这句话同时说明：在真实数据里，「非 IBD 峰」这一参照系根本不存在，KDE 的双峰假设失效，阈值只能退到 15 % 分位这一经验规则。也就是说，模拟数据检验的是算法在最理想形态下的表现，而真实数据检验的是它在假设被破坏后的表现，两者被放在同一张「robust」的叙事里，中间那段落差没有任何量化。

### 错误率越高越稳健，这个结论部分来自「阈值跟着错误率一起放松」

本文的中心主张是「clusIBD can adjust the threshold dynamically based on the genotyping error rate of the input data, it can robustly detect IBD segments」。这句话本身描述的是机制，而不是结果；把它当成结果是本文最大的推理跳跃。阈值上调的直接后果是更多窗口被划入 IBD，召回必然上升；如果同时不报告精度，就无法区分「识别出了原本漏掉的片段」与「把噪声也收进来了」。

文中并非完全没有精度数据，但在高错误率那一端就断了：5 % 错误率下给出的是「约 85 % 的 10 Mb 片段被召回」，而与之配对的 accuracy 只在 0 %、1 %、5 % 的模拟里以图的形式呈现（Fig. 2、Fig. S6），没有把「高召回」与「同等精度的召回」并列成一句可核对的陈述。10 % 以上错误率那一档，作者只写「clusIBD was still able to detect many IBD segments at such high error rates」——「many」是多少、其中多少是错的，全部缺失。一个稳健性主张如果只在召回轴上给出数字，在精度轴上留白，那么它证明的是灵敏度，不是稳健。

### 两个应用场景的验证强度差别极大，而摘要把它们并列

摘要把「ancient DNA analysis」与「criminal investigation」并举，结论也是「promising tool for forensic genetics and ancient DNA analysis」。古 DNA 至少有 30 份真实样本与已发表谱系可比对，法医这一侧的证据是什么？是 18 份人工降解/稀释样本，外加一次把基因型上传到 GEDmatch 的对照（Fig. S15），比较的指标是「summed lengths of IBD segments」——即 IBD 总长度，而不是亲缘判定是否正确。

法医场景真正需要的是数据库检索：从一份未知样本出发，在一个含数十万人的库里找出其亲属，并控制假阳性。本文实现的「across-search」模式在「Implementation」一节只有一句功能描述，全文没有任何一次大规模数据库检索的评估——没有库容量、没有检索时间、没有假阳性率、没有与 GEDmatch 或 FTDNA 的命中率对比。在没有这块数据的情况下把「criminal investigation」写进摘要，属于把功能存在当成性能验证。

### 无法核实（需补充材料）

摘要「outperforms」所依据的具体指标与区间；7 Mb 以下片段被剔除后对七级亲缘检测的影响；古 DNA 一致率 0.50 %、3.02 %、14.07 %、65.71 % 各自的分母与所用样本集（30 或 35）；四对第七级推断的后验概率或似然比；模拟的 500 个片段在每一长度×错误率格内的重复次数；真实家系数据的亲缘结构真值来源（系谱图 S2 的深度与完整性）；GEDmatch 对照所用的算法与参数；across-search 在真实规模数据库上的检索性能。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
