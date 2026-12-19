# CBP 介导的 DOT1L K358 乙酰化增强 DOT1L 稳定性并促进结直肠癌转移（Theranostics，2020）
证据基础：全文（Theranostics，2020；DOI: 10.7150/thno.39013）

## 设计与推断链的匹配度

文章的结构是一条五段式链条：修饰鉴定（质谱）→ 位点验证（K358R/K358Q）→ 稳定性机制（CHX、MG132、RNF8）→ 表型（迁移、侵袭、尾静脉转移）→ 人组织相关性（TMA）。链条本身合理，问题全部集中在第四、五段的统计。

## 只有一种检验，却有四种数据结构

「Quantification and statistical analyses」一节仅两句：数据以 means ± SEM 表示，"Statistical significance was determined by unpaired two-tailed Student's t tests"。而全文的数据结构至少有四类：四臂转染比较（pcDNA / WT / K358Q / K358R）、配对的人癌与癌旁、三级别 IHC 评分、以及 6 只小鼠一组的转移发生率。四臂比较用两组 t 检验意味着 6 次两两检验，既无方差分析也无校正；三级别比较（Fig. 7C）同样如此。方法段的单一化处理与结果段的比较数量不匹配。

## Fig. 7A 把配对设计当独立样本

图注写 TMA 含 "155 normal and CRC tissues"，比较用 "Student's t-test, n = 155"，误差棒为 SD。样本是同一患者的癌与癌旁配对取材，独立单位是"患者"，配对差值才是要检验的量。用非配对检验会低估或高估标准误，方向取决于癌与癌旁的相关性；这里癌旁与癌的乙酰化水平同源，相关性强，非配对检验通常给出偏保守的 P，但作者没有交代为何放弃配对。

## 第二套组织芯片在方法里没有出现

Materials and methods 只描述了一套芯片："155 pairs of human malignant CRC tissues samples matched to their adjacent normal colon tissue samples"。Results 却另写 "a human tissue array including 193 CRC samples from patients with grade I, II, or III"，Fig. 7D 又用 n = 193 比较有/无淋巴结转移。这 193 例来自哪套芯片、与 155 对是否重叠、临床信息从何而来，方法段一字未提。读者无法判断 Fig. 7A 与 7B–D 是两批人还是同一批人，而这直接决定"进展相关性"是否被同一批样本重复计算了三次。

## IHC 评分的尺度被当成连续变量

评分由染色强度（0–3）与阳性率（0–4）两维构成，最终如何合成一个分数（相加、相乘或取其一）文中未写。随后 Fig. 7C、7D 用 t 检验，Fig. 7G 用 Pearson 相关——两者都假定等距尺度，而 0–3 与 0–4 的等级分不满足。等级数据应走 Mann-Whitney 或 Spearman；Pearson 在这里会受极端评分点的牵引。

## 生存分析缺全部关键参数

Fig. 7E 只有一条 Kaplan-Meier 曲线和一句 "reduced overall survival"，没有分组界值（高/低乙酰化的 cut-off 如何定）、没有 HR 与 95% CI、没有风险人数表、没有多因素校正（分期、年龄、部位）。单因素 KM 在 n 约两百的队列里很容易被分期分布驱动，而分期恰恰与乙酰化水平相关（Fig. 7B/C）。

## 动物实验的统计与设计

尾静脉注射每组 "n=6 mice per group"，Fig. 3D 报"转移发生率"，Fig. 3E 报生物发光定量。发生率是二值结局，组间比较应当用 Fisher 精确检验，文中仍归入 t 检验体系；转移发生率的组间差异在 n=6 时对单只小鼠的归类极其敏感。分组是否随机、生物发光读图是否盲法、是否有小鼠被排除，均未交代。

## 离散度前后不一致

Methods 统一写 SEM，但 Fig. 1B、Fig. 2H、Fig. 2I、Fig. 7A、Fig. 7C 的图注写 "means ± SD"，Fig. 3A、3B 写 SEM。同一篇论文里 SD 与 SEM 混用，且未说明每个面板用了哪一种，读者无法从误差棒反推 n 与变异。

DeepSeek
