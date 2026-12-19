# 墨西哥尤卡坦半岛白纹伊蚊本地种群的沃尔巴克氏体感染（*Journal of Insect Science*，2020）
证据基础：全文（*Journal of Insect Science*，2020；DOI: 10.1093/jisesa/ieaa096，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 分型只做了 5 只，而 wAlbA 那一支没有阳性对照

`Molecular Typing of Wolbachia Infection in Ae. albopictus` 一节写"a set of five mosquito samples were further analyzed by PCR to amplify a segment of the wsp gene"，对照设置是"DNA extracted from Ae. aegypti mosquitoes either Wb free (wtMID) or Wb strain B infected (wMIDB) was used as negative and positive controls"。问题在于：wMIDB 只携带 B 型，因此它只能为 wAlbB 那一对引物（183F/691R）提供阳性对照；对 wAlbA 的引物（328F/691R），全程没有任何已知阳性样本。Result 一节也印证了这一点——"the DNA used as positive control obtained from Ae. aegypti previously infected with Wb strain B (wMIDB) showed an amplification fragment for wAlbB, but not wAlbA"。于是在"5 只全部检出 A 型"这个结论里，A 型扩增的可靠性没有任何阳性对照支撑：引物是否真的能扩出 wAlbA、扩增效率如何、会不会把其他 A 超群的菌株一并扩出，都无法判断。一个没有阳性对照的 PCR 阳性结果，在方法学上只能算"有条带"，不能算"检出了 wAlbA"。

### 分型只凭片段长度，没有一条序列

同一节的判读标准是"All samples analyzed showed an amplification product with a molecular size lower than 400 bp corresponding to Wb strain A"与"four of these samples ... showed an amplification fragment for Wb strain B (approx. 500 bp)"。Table 1 给出的预期产物是 wAlbA"~300–400"、wAlbB"~500–600"，两个区间本身就有重叠的余地，而判读完全依靠琼脂糖凝胶上的位置。wsp 基因在 A 超群内的长度变异并不足以单独定株，这正是后来需要 multilocus sequence typing 的原因——作者自己在讨论里写"advanced molecular tools such as the multilocus sequence typing system or deep sequencing analyses ... will help to better characterize the Wb strains"，说明他们清楚这一点。既然如此，摘要里"native Ae. albopictus were naturally coinfected with both wAlbA and wAlbB strains"这句就不应写成已定的结论，而应写成"以 wsp 片段长度判断，疑似同时携带 A 与 B 型"。

### 45 只蚊子是怎么从九个月、每周采样里挑出来的，没有交代

`Study Area` 写"Field collections ... were performed every week from April to December of 2019"，方法写"Weekly"采集、"20–30 traps per locality"，Results 开头写"In total, 45 Ae. albopictus adult mosquitoes (64% female–36% male), among of which was 17 captured with BG-sentinel traps and 28 reared from field-collected eggs using ovitraps, were examined"。从三个地点、三十余周、每地 20–30 个诱蚊器里只得到 45 只白纹伊蚊，说明该种在当地仍处入侵早期、密度极低。但正文没有给出总采集量，也没有说明 45 只是"全部捕到的白纹伊蚊"还是"从中抽取的子样本"。这两种情况下 40% 这个数字的含义完全不同：前者是种群的感染率估计，后者是先抽样再估计，需要加权。同节的另一句"The trapping Ae. albopictus mosquitoes in both adult and egg stages provide further evidence of the early invasion"表明作者也把它当作入侵证据，那么"捕到多少"本身就是结果的一部分，不该只出现在脚注里。

### 76.5% 与 17.8% 的落差没有任何检验，也没有置信区间

Results 明确给出两组：直接捕到的成蚊"76.5% (13/17) of all adult mosquitoes directly captured in the field were positive"，室内羽化成蚊"only few adults of Ae. albopictus reared from field-collected eggs (17.8%, 5/28) showed the presence of Wb genome"。两个比例的差距接近 4.3 倍，是全文最醒目的内部差异，但正文没有做任何组间检验（卡方或 Fisher），也没有给出 95% 置信区间。以 17 只计，76.5% 的 Wilson 区间大约跨越 50%–92%；以 28 只计，17.8% 的区间大约跨越 8%–34%。两条区间几乎不重叠，说明差异可能是真的；但这是读者自己算出来的，文章没有提供。作者给出的解释是环境因素——"the density of Wb infection can be affected under certain environmental circumstances such as high temperature or prolonged light exposure"——却没有测量任何温度或光照数据，也没有排除另外两种更直接的解释：野外捕到的成蚊与室内羽化的成蚊来自不同母系，或者两者的 DNA 质量不同（野外标本在 BG 诱蚊器里放置 24 小时，室内标本在 −20°C 保存）。

### 每地点"平均 13.3%"与总体 40% 的口径不一致

Results 写"Average Wb infection rate by locality was 13.3% and varied between localities (Table 2; Fig. 2E)"，而同一段前面写"Overall Wb infection rate in Ae. albopictus from all the localities was of 40% (18/45)"。三个地点的率若分别是 13.3%、17.8%、8.9%（Table 2 的合计列），其算术平均确实约 13.3%，但合并后的总体率是 40%——合并率比三个地点率的平均值高两倍。这只能说明三个地点的分母极不均衡（有的地点只有个位数），而正文没有给出每个地点的分母。读者看到"平均 13.3%"与"总体 40%"并列，会以为其中一个写错了。同段还有一句"with Tekik showing the highest percentage of Wb infection (>60%) of all mosquitoes tested in that site (33.3% males, 33.3% females)"，>60% 与括号里的 33.3%/33.3% 以及 Table 2 该地点的 13.3% 三者无法并存，这是本节的第三处数字冲突。

### 阳性判读完全依赖一张代表性凝胶图，没有重复与阈值

`DNA Extraction and PCR Screening for Wolbachia Infection` 一节的判读规则是"An amplicon of ~1,000 bp was considered positive for Wb infection"，Fig 2A 的图注写"A representative image showing a group of positive and negative samples (lanes 2–8). An amplicon of ~1,000 bp was considered positive for Wb infection (lanes: 4–9)"。同一句里先说泳道 2–8 是"一组阳性与阴性样本"，紧接着又说 4–9 为阳性，两个范围既不重合也不相接，读者无法判断究竟哪几条带被判为阳性。除此之外，全文没有给出每个样本的 PCR 重复次数、是否有二次扩增确认、条带弱阳性如何处理、以及 45 只样本的凝胶原始图是否全部提供。对一个以"检出率"为唯一输出的研究，判读规则与原始图的完整程度就是结果本身；只给一张"representative image"，等于把 45 个判定压缩成一张示意。

### 无法核实（需补充材料）

三个地点各自的总捕蚊数与白纹伊蚊数；45 只的选取规则；野外成蚊在诱蚊器中停留的时间与保存条件；每组的 DNA 浓度与扩增成功率；wAlbA 引物的阳性对照；wsp 扩增产物是否测序；两位点间是否存在重感染个体的定量信息。以上信息在正文与可见补充材料中均未给出。

DeepSeek
