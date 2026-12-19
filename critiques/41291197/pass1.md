# 升高的 PEDF 通过下调 SNARE 复合物抑制 GSIS 促进糖尿病发生（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09061-0，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 同一批高脂饮食动物在方法节与两张图注里出现两个分母

Methods 的 "Animal studies" 一节明确写 "WT with chow-diet (WT-CD, 13.5% kcal fat, n = 8), WT-KO with HFD (WT-KO-HFD, 60% kcal fat; D12492, ReadyDietech, n = 7) and PEDF-KO with HFD (PEDF-KO-HFD, n = 7)"。但 Fig. 1 的图注把同样三组统一写成 "(n = 8)"：血糖曲线、空腹血糖、葡萄糖曲线下面积三条各自都标 n = 8。到了 Fig. 2，同一批 WT-KO-HFD 与 PEDF-KO-HFD 动物的血清胰岛素与增量比值又标回 "(n = 7)"。方法节给 7、主图给 8、下一张主图给 7，三个数字指向同一批动物。

这不是排版笔误可以解释的，因为 7 与 8 的差别恰好落在统计检验的边缘：三组单因素方差分析在每组 7 只时，Tukey 校正后的最小可检测差异比每组 8 只时大一档；GTT 又是在 0、15、30、60、90、120 分钟六个时间点上做重复测量，"Two-way ANOVA combined with Tukey's or Bonferroni's multiple comparison method" 的自由度直接由分母决定。读者拿到 Fig. 1I–K 上那几颗星号，无法还原它是在 7 只还是 8 只的数据上算出来的，也就无法复算。更实际的问题是：如果实际入组是 7 只，那么图注的 n = 8 意味着把一只未纳入分析的动物算了进去；如果是 8 只，方法节的分组描述又与实验记录不符。两种情形都需要作者给出原始 n 与剔除记录。

### 增量指标被写成两个互为倒数的比，且计算公式在正文里缺失

Fig. 2 图注写 "B ΔG15/ΔI15 and C ΔG30/ΔI30"，即血糖变化除以胰岛素变化；同一篇正文写 "The ratio of changes in insulin and blood glucose significant decreased at 15 min (∆I15/∆G15)"，即胰岛素变化除以血糖变化。两个比互为倒数，数值与方向都不同：按正文的 ΔI/ΔG，数值下降表示单位血糖升幅换来的胰岛素释放变少；按图注的 ΔG/ΔI，数值上升才表示同样的意思。审稿层面这是一个必须钉死的定义问题，因为全文用这个指标支撑"胰岛 β 细胞功能受损"的论断。

更关键的是，Methods 的 "Oral glucose test and in vivo GSIS" 一节在写完 "The insulinogenic index (IGI) was calculated by following formula:" 之后直接换行进入下一节，公式本体不在文本中。也就是说，读者既不能从图注确定分子分母，也不能从方法节取得作者的原始定义，只能靠猜。对一个被写进摘要、被用来区分"分泌减少"与"合成减少"的核心指标，这属于方法学信息的实质缺失，而不是排版瑕疵。

### 胰岛素耐量试验从未在方法节出现，却被用来排除胰岛素敏感性改变

Methods 里只有 "Oral glucose test and in vivo GSIS" 一节：灌胃 2 g/kg 葡萄糖、0 到 120 分钟尾静脉取血、15 与 30 分钟眶后静脉丛取血测胰岛素。全文没有任何一段描述胰岛素耐量试验的胰岛素剂量、注射途径、取样时间与检测方法。但正文反复引用它的结果："Prior to HFD feeding, GTT and insulin tolerance test (ITT) experiments demonstrated that PEDF-KO mice showed no significant changes in glucose tolerance or insulin sensitivity at 2 months of age (Fig. S1F–H)"，以及 "PEDF-KO-HFD did not significantly affect the fasting glucose level (Fig. 1J) and ITT (Fig. S1L–O)"。

这两处不是点缀。第二处承担的是排除性论证——作者要说明 PEDF 敲除改善的是胰岛素分泌而不是胰岛素敏感性，全部依据就是这句话加一张补充图。一个未在方法节登记、没有剂量、没有时间点、没有检测平台的试验，无法承担排除竞争解释的功能。同样缺失的还有离体灌洗的归一方式：Methods 写 "the average release rate was calculated as an assessment of insulin release capacity"，但 20 枚胰岛在 1 mL 缓冲液里释放的胰岛素究竟按胰岛枚数、蛋白量还是 DNA 含量归一，正文没有交代，而 Fig. 2G 的组间差异正是在这个未定义的量纲上比较的。

### 全身 ROSA26 过表达模型无法把因果落点定位到 β 细胞

Methods 写明 PEDF 转基因品系是 "PEDF-ROSA26 Knock-in (PEDF-TG) mouse strain was purchased from Cyagen Biosciences"，ROSA26 位点驱动的敲入是全身性、组成型表达，不是胰岛 β 细胞特异启动子。因此 Fig. 1 里全部体内表型——9 月龄与 12 月龄的糖耐量、空腹血糖、葡萄糖曲线下面积——都产生在一个肝脏、脂肪、骨骼肌同时过表达 PEDF 的背景上。而 PEDF 恰恰被引言定义为 "an adipokine that belongs to the serine protease inhibitor (serpin) family"，其在骨骼肌与脂肪中抑制 IRS 磷酸化的作用已被作者自己在引言中引用。

在这种设计下，正文那句 "PEDF inhibits insulin secretion by β-cells both in vivo and in vitro" 把体内结论直接归因到细胞层面，是没有设计支撑的。真正能谈 β 细胞自主的证据只有两处：离体原代胰岛的灌洗（Fig. 2G，n = 3 只小鼠）与两株胰岛素瘤细胞系。前者每组 3 只，后者是肿瘤来源细胞。要回答"PEDF 是否通过 β 细胞起作用"，需要 Rip-Cre 或 Ins2-Cre 驱动的条件性模型，或用 PEDF 中和抗体在 β 细胞特异性敲除背景下做回补；本文都没做。

同一处设计还浪费了一个很好的内部对照：Fig. S1E 显示 PEDF-TG 与 WT-TG 在 3 到 12 月龄体重无差异。这本来可以有力地支持"表型不依赖肥胖"，但正文只用一句话带过，也没有把体重作为协变量放进任何模型。当结局是空腹血糖与糖耐量时，体重是最强的混杂变量之一，不纳入协变量调整，就默认了组间体重完全可比，而这一点只有一张补充图作为依据。

### 人源证据的组织来源在图注里没有出现，正文却称其为胰岛

Fig. 1 图注的原话是 "A Relative mRNA levels of SERPINF1 from healthy control (18.5 ≤ BMI < 24), overweight (24 ≤ BMI < 27), obesity (BMI ≥ 27) and obesity with T2DM patients (n = 15, 37, 14 and 10, GSE50398)"。这里只说了"来自四组病人的 SERPINF1 相对 mRNA 水平"，没有说样本是胰岛、脂肪还是血细胞。正文却写 "Sequencing analysis revealed that the islet SERPINF1 levels in patients with obesity and T2DM were increased compared with those in healthy controls (Fig. 1A)"，摘要在开篇第二句进一步写 "the expression of pigment epithelium-derived factor (PEDF) is upregulated in the islets of patients with obesity and T2DM"。

全文的立论起点就是"PEDF 在胰岛里升高，而它在 β 细胞里的作用不清楚"。这个起点如果建立在组织来源未标注的公共数据集上，整条论证链的第一块砖就是悬空的。同时，分组用的是 BMI 切点（24 与 27，中国成人超重/肥胖标准）而不是糖代谢指标，obesity with T2DM 一组只有 10 例，正文没有报告四组的年龄、性别、降糖用药分布，也没有做任何协变量调整；"healthy control vs obesity" 与 "healthy control vs obesity with T2DM" 两个比较被说成 "differentially expressed genes commonly identified"，但共同的差异基因清单只在 Table S3，未在正文给出数量。

### 受体鉴定只有敲低实验，没有结合证据

论证 ATGL 是 PEDF 受体的核心是 Fig. 5E、5F：siATGL 转染后 rPEDF 对 Syntaxin 1A、SNAP25、VAMP2 与 p-FOXO1(S256) 的下调被削弱。这是必要性方向的一半证据，方向是对的，但全文没有任何直接的结合实验——没有免疫共沉淀、没有 pull-down、没有表面等离子共振或等温滴定量热，也没有给出结合的解离常数。Fig. S5A 的免疫组化显示 PEDF-TG 小鼠胰岛里 ATGL 表达下调、LR "not detected"，Fig. S5B、C 用 Cq 值比较 RPSA 与 PNPLA2 说明后者表达更高。

用"配体过表达后受体表达下降"来支持受体身份，逻辑上是反的：受体通常不因配体升高而下调，若真下调，更可能是配体-受体复合物内化降解，需要实验区分。而 LR 的排除只靠免疫组化"未检出"与 Cq 值高低，两者都不是定量蛋白水平的证据。Methods 里对敲低效率只有一句 "The interference efficiency was validated, and the knockdown effect was confirmed at the mRNA levels"，数值放在 Fig. S6D，正文没有给出残余表达百分比，读者无法判断"削弱"是部分削弱还是接近完全阻断——这直接决定了 ATGL 是唯一受体还是其中之一。

### 无法核实（需补充材料）

各组真实入组数（7 还是 8）及剔除记录；胰岛素生成指数的原始公式与图注分子分母的对应关系；胰岛素耐量试验的剂量、途径、时间点与检测平台；离体灌洗的归一 basis（胰岛枚数/蛋白/DNA）；GSE50398 的组织来源、临床变量分布与差异基因数量；siATGL 的敲低效率数值；rPEDF 在细胞实验中的工作浓度与在体暴露量；动物是否随机分组、是否盲法判读；胰岛 β 细胞质量、胰岛素总含量与凋亡指标；样本量估算依据。以上在正文与可见的补充材料说明中均未提供，本批判无法核实。

DeepSeek
