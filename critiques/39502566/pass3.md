# 生命不同阶段多重应激事件与代谢综合征发病的关系（*Frontiers in Endocrinology*，2024）
证据基础：全文（*Frontiers in Endocrinology*，2024；DOI: 10.3389/fendo.2024.1419443，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有一句报告规范声明，流程图缺最上面一格

`## Statistical analyses`、`## Subjects and methods` 与文末各声明段落里都找不到 STROBE 或任何等同的清单声明。对一篇横断面研究，这意味着读者无法判断作者是否逐项考虑过应答率、缺失数据、亚组与敏感性分析。Figure 1 的图注只写「Enrollment, exclusion, and inclusion of Kailuan workers as study subjects」，正文对应句是「We screened Kailuan Mining Group's employees, and 672 employees agreed to participate in our study」——「screened」之后直接跳到「agreed」，中间那一格（被接触或被邀请的人数）是空的。排除的 46 人分项相加正确（23 + 7 + 16 = 46），但这 46 人只占同意者的 6.8%，真正决定样本代表性的那一层完全没有数字。

同一处还有时间信息的缺失：全文没有出现调查年份。读者只能从表 1 的年龄（37.4 至 38.5 岁）与出生窗（1976 至 1978 年）反推调查发生在哪一年前后。对一篇以 1976 年地震为暴露的研究，暴露与结局相隔多少年是核心变量，把它留给读者推算，等于让复现者自己补一个方法学参数。

### 同一个百分比在摘要、正文、表格里出现三种口径

摘要 Results 的写法是「MetS incidence increased with the increasing number of traumatic events, except for in the no exposure group (17.9% in 1-exposure group, 24.7% in 2-exposure group, and 48.4% in the 3-exposure group)」。正文 `## Demographic features` 的写法是「Except for the no exposure group (19.7%), the incidence of MetS increased with the increasing number of traumatic events: 17.9% in the 1-exposure group, 24.7% in the 2-exposure group, and 48.4% in the 3-exposure group」。表 1 则把两个数并列在同一行「MetS Yes 36(19.7) 47(17.9) 37(24.7) 15(48.4)」。三方对照可知：摘要的括号里少了未暴露组的 19.7%，而这个缺失的数字恰好是唯一能与 17.9% 形成反序的参照点。摘要用「except for」制造了一个例外，正文用「Except for」把例外降为从句，表格把反序如实摆出但没有任何文字提示。同一个事实在三处被三种句法处理，效果是越靠前的文本越支持单调递增。

第二处三方不一致在表 2 的上标。表 2 的「Yes」行给八列分别标了 a、b、c、d、e、f 的组合，其中 3-exposure 组标「c」，e 组标「a, c」。若按标准做法把上标理解为「与之无统计学差异的组别」，则 3-exposure 组应与 c 组（20.3%）无差异，而正文声称它显著高于未暴露、a、b、f 四组、对 c 一字未提；e 组（39.2%）标「a, c」意味着它与 b、d、f 有差异，正文却只写了它与 b（14.3%）的比较。表注只有一行解释 a 至 f 各代表哪种暴露组合，没有说明上标代表「有差异」还是「无差异」，也没有说明多重比较是否校正。第三个问题是「No」行（未患 MetS）也带了同一套上标——比例检验只需在患病行标注，两行同时标注会让读者误以为作者做了两组独立检验。

### 表 3 缺行、缺参照说明、缺模型诊断

表 3 只有四行暴露项、两行吸烟项与常数项，共七行。正文对此的解释是「Other confounding factors did not enter the statistical equation」，说明实际执行了某种变量筛选，但 `## Statistical analyses` 通篇只有「MetS influencing factors were identified via multivariate logistic regression analysis」一句，没有交代方法（进入法、逐步法、后退法）、进入与剔除的判据（P 值阈值或信息准则），也没有交代是否有强制纳入的变量。表里既然没有教育、收入、饮酒、病史四组行，读者无法区分「未纳入模型」与「纳入后被剔除」——两者对结论的解释完全不同：前者是遗漏，后者是已控制。

表 3 的首个数据行「No Exposure 0.001」是一个只有 Sig 列、没有 B、S.E.、Exp(B) 与置信区间的行。这是软件对参照类整体检验的输出片段的误贴，但在版面上它看起来像一个 P = 0.001 的显著变量，而实际上参照类不可能有 OR。同一张表的 95% CI 两列在抽取文本里连成一串（如「0.963 0.342 2.715」），缺少列分隔，读者只能靠列序猜下限与上限。模型层面的常规报告——样本量、事件数、Hosmer–Lemeshow、−2 对数似然、AUC——一项都没有；对一篇把「independent risk factor」写进摘要的论文，这几项决定了 3.134 到底是效应还是噪声。

### 连续型代谢指标全部只在图上，图注不给误差定义

`## Association of exposure to stressful events and the risk of MetS` 一节的全部文字是「With increasing stress events, the mean of waist circumference, SBP, DBP, and FBG were significantly increased. No significant differences among the four groups were observed in HDL-C, and LDL-C.」七个指标（腰围、收缩压、舒张压、空腹血糖、甘油三酯、HDL-C、LDL-C）没有给出任何一组的均值、标准差或样本量，全部只出现在 Figure 2。Figure 2 的图注只有「*P<0.05」与缩写表，没有说明误差棒代表 SD 还是 SEM，没有说明用的是什么检验（四组比较用 ANOVA，但「随应激事件增加而升高」是趋势命题，需要趋势检验），也没有说明是否做了多重比较校正。

这构成一个循环：MetS 的判定正是这五项指标的阈值组合，所以把五项指标再报告一遍并不提供新信息，真正需要的是各组在每一条判据上的达标率（例如三期中腰围达标、血压达标、血糖达标各占多少）。有了这张表，读者才能知道 3-exposure 组偏高的患病率是腹型肥胖推上去的还是血糖推上去的；没有这张表，四组之间的差异在成分层面是不可解释的。甘油三酯出现在图注里，正文既没说显著也没说不显著，属于报告遗漏。

### 单位、缩写与术语的失守处

CRH 一节只给数值不给单位：`## Association of exposure to stressful events and CRH levels` 写「no exposure group and 1-exposure group were similar (147.5 vs.143.5)」，「2-exposure group was mild higher than that in no exposure group (158.8 vs. 147.5)」，「3-exposure group was mild lower than that no exposure group (133.8 vs. 147.5)」。四个数字没有单位、没有离散度、没有检验统计量与 P 值，而这正是全文唯一的机制指标。`## Biochemical measurements` 对 CRH 的描述只有「CRH levels was measured by enzyme-linked immunosorbent assay (ELISA)」一句，没有试剂盒来源、检测下限、批内与批间变异，而血浆 CRH 的稳定性对采血管、离心温度与冻存时间极敏感——文中写的是「centrifuged samples at 3000 g at room temperature for 10 min」，室温离心这一细节足以让复现者怀疑读数。

术语层面还有三处：`## Biochemical measurements` 把总胆固醇写成「fasting serum total cholesterol triglycerides (TC)」，把 TC 与 TG 塞进同一个名字，而同句前面已经单独列过「fasting triglycerides (TG)」；MetS 判据第 4 条用「diagnosed with glycuresis」指糖尿病，非通行写法；表 1 的「Alchol use」拼写有误。`## Discussion` 反复使用「mild higher」「mild lower」，而「mild」在统计学上没有定义，用在四组间无差异的数值上，实际效果是把噪声写成趋势。缩写的首次定义也不完整：MetS 在摘要首次出现时已展开，CTQ 与 LES 在 `## Subjects` 中先出现缩写再给出全称，CRH 在摘要 Methods 中写作「Corticotropin releasing hormone(CRH)」，括号前缺空格。

### 伦理、资助、数据可得性与注册

`## Ethics statement` 写「The studies involving humans were approved by Ethics Committee of the First Hospital of Hebei Medical University」，没有批号，也没有说明审批覆盖的年份范围（研究跨越 1976 年暴露信息的回溯采集与若干年后的现场调查）。知情同意为书面，这一点写得明确。数据可得性写「The original contributions presented in the study are included in the article/supplementary material. Further inquiries can be directed to the corresponding author.」，但 PMC 正文页面没有任何补充材料链接，正文中也没有个体数据、CTQ-SF 与 LES 的计分规则细目、ELISA 原始读数或分析脚本；626 人的数据集既未公开也没有存储库编号或访问条件。全文没有临床试验或观察性研究的注册号。

还有一处内部不一致：文末没有任何资助（Funding）段落，而 `## Author contributions` 中通讯作者 XW 的角色里写着「Funding acquisition」。声明段落与作者角色对不上，属于典型的模板拼接痕迹。利益冲突声明为无，这一点是清楚的。作者贡献按角色分列，十三位作者的分工写得具体，但没有任何一位被标注为「Guarantor」或数据保管人，结合数据不可得，复现责任无法落到具体人。

### 无法核实（需补充材料）

被邀请人数与应答率；调查年份；STROBE 清单是否实际使用；表 2 上标的定义与多重比较方法；表 3 的变量筛选方法与模型诊断；CRH 的单位、试剂盒、检测下限与变异系数；各代谢指标的组均值与达标率；甘油三酯的结果；伦理批号；资助来源与资助号；补充材料是否真实存在及其内容。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML 而非出版方 PDF 排版版，因此没有页码，也没有期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿；文本保留了 Frontiers 的 Publisher's note，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代，文末也没有列出评审人姓名或评审历史。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
