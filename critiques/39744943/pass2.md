# 全外显子组关联研究揭示遗传变异对鼻咽癌肿瘤微环境组分的影响（*The Journal of Clinical Investigation*，2025）
证据基础：全文（*The Journal of Clinical Investigation*，2025；DOI: 10.1172/jci182768，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「发现了三个变异」与「表里五个关联」不是同一件事，而摘要只写了前者

摘要的原句是「We unveil 3 germline genetic variants linked to NPC susceptibility: a common rs2276868 in RPL14, a rare rs5361 in SELE, and a common rs1050462 in HLA-B」。结果节的实际内容是：「stepwise conditional analysis uncovered 3 independent associations, including rs1050462 in HLA-B and 2 known associations with HLA-A: A_62_Q and HLA-DQB1*03:01:01」。也就是说，独立关联共五个，其中两个是既往已报道的 HLA 关联（作者自己标为「known」）。

把「五个关联中的两个已知」写成「三个新变异」，在摘要层面制造了新发现多于实际的印象；同时，被计入「三个」的 rs1050462 位于 HLA-B，而 HLA 区域是鼻咽癌遗传学中被研究得最透彻的区段，其「新」的成分需要更谨慎的界定。复现阶段还有一处措辞含混：「Logistic regression analysis confirmed significant associations of the 4 variants in RPL14 and HLA loci」——「4 variants in RPL14 and HLA loci」既可以读成「RPL14 与 HLA 两个位点上的 4 个变异」，也可以读成「RPL14 位点内的 4 个变异」，读者无法确定复制的到底是哪几个。

### 家族性病例的效应更大，但这个亚组的统计基础最薄弱

作者反复强调「the more pronounced genetic risk observed in familial cases (ORFHNPC = 1.575) compared with sporadic cases (ORsporadic_NPC = 1.200)」，并把它作为「在家族聚集性样本中富集易感位点」这一策略成功的证据。

这个解释在方向上合理，但证据强度被夸大。FHNPC 组只有 409 例，对照组 2,328 例；在这个规模下，OR 的置信区间通常跨越 1.3 到 1.9，而作者只给点估计与 p 值，没有给区间。同时，这一组的基因组膨胀因子是 0.89——小于 1 意味着检验统计量整体偏保守，而在小样本中这往往与效能不足同时出现。一个效能不足、λ 偏低的亚组给出更大的 OR，最可能的解释是抽样波动而非生物学上的效应放大。作者既没有做两组的异质性检验（例如在合并模型中加交互项，检验 OR 是否真的不同），也没有报告 OR 的置信区间，因此「家族性病例效应更强」目前只是一个未经验证的观察。

### 从关联到机制，中间隔着报告基因与过表达

论文的机制部分由四条线构成：rs2276868 位于 RPL14 启动子区 → 荧光素酶报告基因显示 [T] 构建活性更低 → NKRF 优先结合 [C] 等位 → RPL14 抑制 EBV 与肿瘤生长；SELE-S149R → 结构模型显示侧链延长 → HUVEC 过表达突变体迁移与成管增强 → 共移植促进肿瘤生长与转移。

每一条线单独看都成立，合起来却停在「一致性」而非「因果性」。荧光素酶实验用的是分离的启动子片段，脱离了染色质环境；ChIP 证明 NKRF 结合该区域，但没有做等位特异的 ChIP（即证明 NKRF 对 [C] 与 [T] 的结合亲和力确实不同），而这是「等位特异性转录调控」最直接的那个实验。RPL14 那一侧用的是 siRNA 敲低与慢病毒过表达，两者都会把蛋白量推到远离生理的范围；文中没有测量 NPC 细胞系中 RPL14 的基线表达，也没有做剂量梯度，因此「抑制」与「促进」的结论只在「远低于或远高于基线」的区间内成立。

SELE 那一侧的问题更明显。HUVEC 被工程化过表达 SELE-WT 或 SELE-MUT，内源 SELE 并没有被敲低。在这种背景下观察到的迁移与成管差异，可能是过表达总量差异或质粒转染差异造成的，而不一定是 S149R 本身的功能获得。要证明是突变而非表达量在起作用，至少需要：定量确认两种细胞的 SELE 表面丰度相同（流式）、在敲低内源 SELE 的背景下回补两种等位、以及一个中和抗体或 E-selectin 拮抗剂（文中自己在讨论中提到了 uproleselan）的阻断实验。三者都没有。

### 遗传风险的「中介」结论，建立在横断面数据与肿瘤标志物之上

这是全文因果表述最强、证据最弱的一处。摘要写「we reveal that the polygenic risk for NPC is mediated by EBV infection status」，结果节写「Interaction analysis further confirmed ... (Pinteraction = 0.03)」，讨论进一步写「the predictive performance of the rcPRS for NPC is influenced by the serological status of EBV activation, suggesting that polygenetic risk in NPC can be modified by internal environmental factors, such as EBV」。

三个问题叠加。第一，交互不是中介，前文已述。第二，被用作分层变量的 IgA-VCA 是鼻咽癌的诊断标志物，滴度随肿瘤负荷变化，在病例中阳性很可能是疾病的结果。第三，样本是 1,018 例病例与 774 例对照的横断面血清学数据，没有任何时间先后信息。要支持「EBV 状态修饰遗传风险」，最少需要前瞻性队列中「入组时 EBV 阴性/阳性 → 随访发病」的设计；要支持「中介」，还需要在因果图里排除「疾病 → EBV 标志物」这条反向路径。目前的证据两者都不支持，而 P = 0.03 这一边缘值在多重比较未校正的情况下更不足以承担摘要级别的断言。

### 单细胞数据回答的是「在哪里表达」，不是「对微环境有什么遗传效应」

论文的框架性主张是「genetic effects on tumor microenvironment components」，标题也把 TME 放在核心位置。支撑它的证据是：RPL14 在所有细胞类型中广泛表达、在恶性上皮细胞中尤高；SELE 特异表达于内皮细胞；NOTCH3 与 HLA-II 主要在基质与免疫细胞中表达。

这些是表达定位，不是遗传效应。要证明「遗传变异影响 TME 组分」，需要的是按基因型分层比较微环境构成（例如 rs5361 携带者肿瘤中的血管密度、内皮细胞比例、免疫浸润），或在不同基因型的细胞中做功能实验。本文在 SELE 这一侧做了体外与共移植实验，算是补上了功能；但在 RPL14 这一侧，单细胞数据只用来论证「表达在哪里」，随后的功能实验全部在肿瘤细胞系里做，没有涉及微环境的其他组分。把「表达定位」与「遗传对 TME 的影响」并置在同一个框架里，会让读者以为两者都已被证明。

### 生存分析的效应量处在边界，且校正变量不足

「lower RPL14 expression levels were observed in NPC tissues compared with control samples (Figure 7I) and were associated with worse overall survival in NPC patients from an independent cohort (n = 150; PCox = 0.03; HRCox = 0.64, 95%CI = 0.43–0.95; Figure 7J)」。

HR 0.64 的置信区间上限 0.95 与 1 只差 0.05，p = 0.03，属于典型的边界结果。方法节写「Cox’s proportional hazards model was applied with age and sex fitted as covariates」——只有年龄与性别。鼻咽癌的生存受分期、放化疗方案、EBV DNA 载量强烈影响，这三项都没有进入模型。在一个 n = 150 的队列里，少校正一个强预后因素就足以让 HR 移动 0.1 以上。这条结果可以作为一个提示性观察，但不适合作为「RPL14 是预后相关抑癌因子」的独立支撑。

### 无法核实（需补充材料）

rs1050462 是否为既往已知的 HLA 关联；复现阶段「4 variants」的具体名单；FHNPC 与散发组 OR 的置信区间及异质性检验；等位特异 ChIP 或 EMSA；HUVEC 表面 SELE 丰度的定量比较；内源 SELE 敲低后的回补实验；E-selectin 拮抗剂阻断实验；按基因型分层的微环境构成分析；生存模型中的分期、治疗方案与 EBV DNA；Pinteraction 的交互模型设定。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
