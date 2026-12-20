# 隔日禁食预康复减轻脊髓损伤后的继发性损伤，并与阶段依赖性 SREBP1 相关代谢—免疫重塑有关（Molecular Neurobiology，2026）
证据基础：全文（fulltext；DOI: 10.1007/s12035-026-06139-6）

## 版本与同行评审状态

这份文本是 Springer 排版后的在线全文：有 Supplementary Information 提示行、有 Publisher's Note、有 Author Contributions 与 Declarations 分节，格式特征符合期刊定稿版，而不是作者投稿件或预印本。文中没有出现同行评审报告、决策信或开放评审链接，也没有任何"reviewer"字样，因此是否经过外审、几轮、审稿意见如何处理，均无法从这份文件核实。预印本情况同样无法核实：参考文献里没有指向 bioRxiv 或 medRxiv 的自引，但本文正文没有声明"已在预印本服务器发布"或"未发布预印本"。另有一处记录层面的瑕疵：文首元数据中的标题在"and Is Associated with"处被截断，与正文标题不完全一致，说明这份导出记录本身不完整；据此推断，任何依赖该记录做文献归档的系统都可能得到不完整的题录。期刊年份标注为 2026，DOI 形如 s12035-026-06139-6，属于卷期未定的在线先发形态，卷号与页码未见。

## 方法节被图注挤占

正文结构有一处明显的错位：标题为"Statistical Analysis"的小节，紧接其后的却是图 1 的完整图注——从"EODF prehabilitation improved functional recovery and reduced histopathological damage after SCI"起，到"*p < 0.05, **p < 0.01……ns, not significant"止。真正的统计描述段落，出现在图 7 图注之后、Results 之前。也就是说，七幅图的图注被整体插进了方法部分，读者按目录找统计方案会先读到一段结果陈述。这类错位通常源于排版或格式转换，但它实际影响到可读性与可核查性：读者在方法节里看不到方差分析的具体模型，却先看到"n = 6 biologically independent mice per group"这样的结果信息。同一文本内还有若干校次问题：引言标题写作"MIntroduction"，一处"effects onSREBF1"缺空格，图 7 标题把 proportion 拼成 propotion，图 4 图注把 Dunnett 写成 Dunnettt。这些不影响科学结论，但提示校对环节较松，读者对数字的信任需要自行加一层核验。

## ARRIVE 承诺与实际条目

伦理声明写"were conducted in accordance with the ARRIVE guidelines"，那么在文本里应当能找到与之对应的要素。逐项对照，至少四项缺失或含糊：随机化的实施方法（只写 randomly assigned，未写序列如何产生）；样本量依据（未做功效计算，也未说明 46 只/组从何而来）；纳入排除与脱落流向（未给各阶段动物数，未给死亡与剔除原因）；围手术期镇痛与麻醉监测（只写戊巴比妥 40 mg/kg 与术后补液，未提镇痛药、体温维持、呼吸监测）。此外，人道终点只设了体重下降 20% 一条，且报告"无动物触及"，但没有交代观察频率与判定者。饲养环境的丰富化、单笼与群养、手术与行为测试的时间关系也未描述。这些并非吹毛求疵：在脊髓损伤这类手术创伤模型中，镇痛缺失会通过应激通路影响炎症指标，而炎症指标正是本文的核心结局之一。

## 统计报告写到了哪一层

值得肯定的是，作者把预设两两比较的校正后精确 P 值集中放在补充表 S6，这比只给星号的做法进了一步；数据以均数±标准差呈现，也说明了 n 指生物学独立动物。不足在于颗粒度：正文用"p < 0.05 to p < 0.0001"这种区间表述代替具体值，读者无法判断某个终点的实际显著性；全篇无效应量与置信区间；重复测量模型未报球形性检验与校正方式；"appropriate post hoc multiple-comparison tests"与"the corresponding nonparametric tests"两处都是不落地的措辞，读者不知道哪几个数据集走了非参数路线。Western blot 一节写"Three animals were included in each group, and independent replicates were performed in triplicate for each sample"，"独立重复三次"与"技术重复三次"混在一起，且未说明是否提供未裁剪原图、抗体货号与稀释比（RRID 未见，稀释比只指向补充表 S4/S5）。内参只用 α-tubulin 一种，未做总蛋白或第二种内参的交叉验证。

## 数据与代码的可得性

数据可得性声明是"All data supporting the findings of this study are available within the paper and its Supplementary Information"。这句话在形式上满足了期刊要求，在实质上等于不共享：行为学逐只数据、ELISA 标准曲线、Western blot 原始曝光图、免疫荧光原始视野均未存放于任何公共库，也没有给出补充材料的独立访问号。文中有可复现的正面例子——shRNA 靶序列（5′-CAGTCTGCTTTGGAACCTCATTTCAAGAGAATGAGGTTCCAAAGCAGACTG-3′）与对照序列、AAV 血清型与滴度、试剂盒货号、软件版本（GraphPad Prism 10、ImageJ v1.54f）都写全了，这部分做得比多数同类文章好。缺口在于图像类证据：没有任何一句说明原始图片是否可索取，也没有说明多色荧光图是否与其他通道同批拍摄、亮度对比度是否统一处理。对于一篇把"iNOS/Arg-1 荧光强度比"作为主要终点之一的论文，这一项不可核查会直接影响结论的可复核性。

## 伦理批件与动物福利

动物伦理批件为同济大学动物伦理委员会的 TJBH07324101，文中出现两次，编号一致，声明同时提到机构标准。可核查的边界在于：批件覆盖范围是否包含 AAV9 鞘内注射与四周隔日禁食这两项操作，文本没有说明；这两项在多数机构的审批中属于需要单独列明的程序。福利方面，禁食期自由饮水、体重日测、20% 作为终止线，都属于规范做法；缺的是福利评分（如 MGS 或 Grimace 量表）与镇痛记录。麻醉用戊巴比妥钠，正文标了 CAS 号 57-33-0 与纯度，但对重复给药或补麻醉没有说明。

## 利益冲突、基金与署名

利益冲突声明为"no competing interests"，无更多细节。基金两项：国家自然科学基金 82405529 与上海市第四人民医院科研启动基金 sykyqd02601。这里有一个值得注意的信息错位：文首署名单位是同济大学医学院，而基金来源之一是上海市第四人民医院，两者的关系（作者是否在该院任职、实验是否在该院完成）文中未作说明。若实验场地与伦理批件单位不同，读者需要知道动物饲养与手术究竟在哪家机构的屏障内完成，因为这关系到 SPF 状态与微生物监测结果的可比性——文中恰好强调了"常规微生物监测全部阴性"，却没有说监测由哪家机构执行。作者贡献按 CRediT 风格列出，前两位作者标注同等贡献，通讯与监督角色归于 Nianyi Sun 与 Yu He，这部分清楚。

## 图注与统计标注的一致性

七幅图的图注都把统计方法写进去了，这是好做法，但有两处需要读者自行对齐。图 2 的图注写"n = 3 biologically independent mice per group at each time point"，而图 1 的图注写 n = 6，同一篇文章里不同终点的样本量相差一倍，正文没有解释为何分子指标只用 3 只。图 3 有 16 个面板（A–P），图 4 有 24 个面板（A–X），每个面板对应一个时间点的一个指标，图注只笼统写"one-way ANOVA followed by Dunnett's multiple-comparisons test"，未说明 Dunnett 的对照是 SCI 组还是 sham 组；从结果叙述推断应以 SCI 组为对照，但图注没有写死。此外，图 1E 的病灶空洞面积以"占脊髓横截面总面积的百分比"表示，每只动物取三张切片平均，这个定义清楚；而图 7 的 TUNEL 阳性比例以视野内 DAPI 核数为分母，两张图的"比例"含义不同，读者容易混用。

DeepSeek
