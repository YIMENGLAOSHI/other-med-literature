# TMEM16A 经 WNK1 依赖途径抑制血管紧张素 II 诱导的基底动脉平滑肌细胞迁移（*Acta pharmaceutica Sinica. B*，2021）
证据基础：全文（*Acta pharmaceutica Sinica. B*，2021；DOI: 10.1016/j.apsb.2021.04.013，PMC 正文 HTML）

## 第三遍：试剂表、命名与报告规范

### 同一支抗体被同时写成 MLC20 和 MLCK

"Reagents" 一节的第一句是 "Antibodies to MLC20 (ab76092), p-MLC20 (ab79935), MLCK (ab76092), p-MLCK (ab200809), TMEM16A (ab53213) were from Abcam Biotechnology Inc"。MLC20 与 MLCK 后面的货号完全相同，都是 ab76092。一支抗体不可能既是 20 kDa 的肌球蛋白轻链又是约 130 kDa 的肌球蛋白轻链激酶；两个蛋白在本文的证据链里分处两端（MLC20 是表型读数，MLCK 是被排除的替代通路），若两者用的是同一支抗体，那么 Fig. 3E–F "TMEM16A 不影响 p-MLCK" 这一阴性结论就无法成立。这一处必须核对原始货号。同类问题还有 "Merk, Germany"（Merck 拼错）、"Bio-Red, Hercules, CA, USA"（Bio-Rad 拼错）、"Softron, Tokyo, Janpan"（Japan 拼错），以及 "to ensure the reliability of singe values"（single 拼错）、"atherosclerotic plague progression"（plaque 拼错）、"other integins in the integrin family"（integrins 拼错）。这些错误集中在方法与试剂两节，说明这两节在投稿前没有被逐行校对。

### ROCK2 的 siRNA 序列中间有空格，长度也不对

"siRNA transfection" 一节列出三条序列："TMEM16A siRNA (5′-CUGCUCAAGUUUGUGAACUTT-3′), ROCK2 siRNA (5′-GAGCAACAUGGAAAU AGAUAUGACA-3′), and WNK1 siRNA (5′-GGUGUCGGCAAAUCCUUAATT-3′)"。ROCK2 那条在 "GAAAU" 与 "AGAUA" 之间有一个空格，去掉空格后是 25 个碱基，而另外两条都是 21 个碱基（19 nt 配对区加 2 nt 突出端）。25 nt 的 siRNA 在设计上不常规，且中间的空格会让读者无法判断这是一条序列还是两条序列的拼接。序列是复现 siRNA 实验的唯一入口，这条序列目前不可直接合成。

### 同一个小鼠品系在文中三个名字

方法节写 "The vascular smooth muscle-specific TMEM16A transgenic mice (SMTg) were produced by Cyagen"，结果节写 "AngII-induced hypertension was created in vascular smooth muscle specific TMEM16A knock-in mice (SMTg)"，另一处又写 "male TMEM16A overexpression mice"。转基因（transgenic）、敲入（knock-in）、过表达（overexpression）在遗传学上是三种不同的改造方式，构建策略、拷贝数、表达水平与内源位点的关系都不同。SMTg 的真实构建方式只写在 "as previously reported" 里，本文没有交代是随机整合的转基因还是定点敲入。这一点直接影响对 Fig. 6A–B "TMEM16A was steadily expressed at a high level in the primary cultured BASMCs of SMTg from passages 2–8" 的解读：若是随机整合转基因，表达水平的批次差异会很大；若是敲入，则表达受内源调控。

### 声称遵循 ARRIVE，但随机化与盲法两项都没有落地

"Animal model" 一节写 "Animal studies were reported in compliance with the ARRIVE guidelines."，随后写 "male TMEM16A overexpression mice and their littermate controls at 8–10 weeks were randomly divided into two groups (AngII treatment or not)"。这里有两点对不上。第一，实际分析的是四个组（Cre 生理盐水、Cre AngII、SMTg 生理盐水、SMTg AngII），文中却只描述了"随机分为两组"；随机化的单位、方法与分配隐藏都没有写。第二，ARRIVE 的关键条目之一是"评估与测量阶段的盲法"，而全文关于盲法只有 "Blinded data analysis was performed using GraphPad Prism 5.0" 这一句——把软件当成盲法程序。样本量依据（为何每组 5 或 6 只）同样没有说明。既然主动引用了 ARRIVE，这三项就应当逐条对应，而不是只在方法节挂一个名字。顺带一提，方法里写"随机分为两组"，而统计图里出现的是四个组，读者连"随机化发生在哪一步"都无法还原。

### 没有资助声明，也没有原始数据可得性说明

全文有 "Author contributions"（"Yongyuan Guan and Yanhua Du designed the study... Other colleagues assisted with the experimental operation or data collection."），有 "Conflicts of interest"（"All the authors declared no competing interests."），有动物伦理段落（"All animal experiment procedures were performed in accordance with the policies of the Sun Yat-sen University Animal Care and Use Committee"），但没有资助来源，也没有数据可得性小节；"Supplementary data" 只写 "Supporting data to this article can be found online at https://doi.org/10.1016/j.apsb.2021.04.013"。本文的原始数据是 Western blot 原图、Transwell 与免疫荧光图像、以及每周的血压读数，这三类都没有存放编号或源数据表。作者贡献里的 "Other colleagues" 也没有具名，无法对应到具体工作。

### 六处"如前所述"却没有一处可查

方法节反复用回溯式表述代替具体步骤："The AngII-induced hypertensive model was created as we previously described."；"The vascular smooth muscle-specific TMEM16A transgenic mice (SMTg) were produced by Cyagen... as previously reported"；"The basilar artery smooth muscle cells (BASMCs) were isolated and cultured as we previously reported."；"Gene silencing with gene-specific small interfering RNA (siRNA) was performed according to the method described previously."；"Tissue preparation and immunofluorescence staining... Immunofluorescence staining was carried out as described previously."；"Adenovirus was infected according to the protocol previously described."。六处指向的对象都是作者自己的前作或既有流程，但正文的夹注并不给出可检索的标识，`## References` 一节又只有题目（约四十条，无作者、无期刊、无年份）。对一篇核心模型与细胞来源都依赖前作的论文，这等于把方法链的起点留在了文外：读者既无法判断 SMTg 到底是转基因还是敲入，也无法知道 BASMC 的鉴定标准与前作是否一致。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文末尾有一句与评审直接相关的说明："Peer review under responsibility of Chinese Pharmaceutical Association and Institute of Materia Medica, Chinese Academy of Medical Sciences."，它确认了评审由学会而非出版社组织，但评审类型（开放评审、单盲或双盲）与审稿意见是否公开仍未交代。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1016/j.apsb.2021.04.013 与 2021 年的出版信息。需要说明的是，参考文献只剩题目很可能来自抓取时的字段丢失；但 MLC20 与 MLCK 共用货号、ROCK2 siRNA 序列含空格、SMTg 三种命名并存、盲法被写成软件、血压数据测得却未报五项属于正文内容本身，不因抓取方式而改变。是否存在后续更正，无法核实。

DeepSeek
