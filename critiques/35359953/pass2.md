# IL25 通过上调转录因子 GLI1 增强小鼠结肠炎相关肿瘤发生（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.837262，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 一个 p = 0.1174 的结果被写成了支持性证据

Results 一节的开头就是全文唯一的人体生存外部验证："we analyzed the GEO dataset GSE17258. Although their difference was not statistically significant (p = 0.1174), it was shown that the OS of the IL25-high expression group was even 29.1 months shorter than that of the low expression group in Stage III & IV patients"。

作者自己写明了不显著，随后立刻用一个 29.1 个月的绝对差把结论拉回支持方向。这在统计学上是不能做的：29.1 个月的差值在 p = 0.1174 的检验下，与"两组没有差异"完全兼容；一个不显著的差值既可能来自真实的效应，也可能来自个别长生存病例的删失时点。把"even"这个词加在 29.1 上，读者读到的是"差距竟然这么大"，而数据说的是"这个差距无法与零区分"。

这段还有一处细节值得追：作者写的是 "in Stage III & IV patients"，即一个亚组；而亚组分析的样本量、事件数与分组阈值都没有给出。在一个已经预先缩小的亚组里得到一个不显著的结果，再以绝对差值叙述，是典型的"方向对了就当证据"的写法。全文的摘要与讨论都没有提这个 p 值，只保留了"IL25 与不良预后相关"的结论——人体预后的外部验证因此实际上是缺失的。

### 全文有两处互相矛盾的凋亡结论，引用的是同一张图

Results 第二节写 "Furthermore, enhanced apoptosis showed by Tunel staining was observed in tumors of IL25KO mice (Figure 2J)"。到了第四节，同一批数据被反过来描述："Since the proliferation, apoptosis, and colon length had no difference between WT and IL25KO (Figures 2D, I, J and Figure S2A)"。

同一张 Fig. 2J 在一处是"KO 组凋亡增强"，在另一处是"两组凋亡无差异"。这两句话支撑的推论方向相反：前者支持"IL25 缺失使肿瘤细胞更易凋亡"，后者是作者用来论证"表型不是靠增殖或凋亡改变、而是靠干性维持"的前提。后一个推论是全文的核心立论，它恰恰需要"没有差异"这个版本。

文本没有交代哪个版本是作者的最终判断，也没有给出 TUNEL 阳性的定量结果。一个需要"无差异"来支撑机制归因的实验，在另一处被写成"有差异"，这两句话同时留在正文里，说明成稿没有做过一致性核对。审稿人本应在第一次出现时就要求作者给出 TUNEL 阳性率的数值与统计，而不是让它以两种相反的叙述各出现一次。

### "肿瘤形成被抑制"与"肿瘤数量无变化"不能同时成立

摘要在第三句写 "Genetic deletion of IL25 inhibited tumor formation and growth and prolonged survival in AOM/DSS-treated mice"。Results 的原话是 "While total tumor numbers were no obvious change, the tumor size of IL25KO mice was smaller than WT in 10-week (Figure 2D)"。

数量不变、体积变小，对应的是"生长受抑"，不是"形成受抑"。形成（initiation）的读数是肿瘤个数，这个读数在 10 周时没有变化。到 16 周加化疗的实验中，作者写 "IL25 deletion significantly decreased tumor numbers and size in 16-week"，数量才出现差异——但那是叠加了奥沙利铂之后的读数，不能反推 IL25 缺失本身抑制了肿瘤形成。

这个区分不是咬文嚼字。AOM/DSS 模型里，"形成"对应的是 AOM 诱发的 APC/β-catenin 突变克隆在炎症中扩张，"生长"对应的是已形成腺瘤的增殖。前者若不受影响，那么"IL25 维持干性从而驱动肿瘤起始"这一叙事就缺了最直接的一环；本文实际证明的是"已形成的肿瘤长得更小、在化疗下更少"。摘要把两者合并成一个动词，读者得到的是一个更强的结论。

### "IL25 主要由癌症干细胞表达"与作者自己引用的 tuft 细胞结论冲突

摘要第四句写 "IL25 is mainly expressed by cancer stem cells in the colorectal cancer microenvironment"。支撑它的证据是 Fig. S3E、S3F 的免疫荧光共定位——DCLK1+ 或 CD133+ 细胞里有 IL25 信号——以及 LoVo 成球细胞比对照细胞 IL25 表达更高（Fig. S3D）。

讨论里，同一位作者写了另一句话："In the intestine, tuft cells are the main producers of IL25 in the steady state"，并且进一步说 "DCLK1+ tuft cells which are the main producers of IL25 in the intestine"。tuft 细胞是终末分化的上皮细胞，不是癌症干细胞；两句话的"主要来源"指向两种不同的细胞。作者用 DCLK1 作为桥梁把两者连起来（DCLK1 既是 tuft 细胞标志也是 CSC 标志），但 DCLK1 的这两种身份在文献里本就是有争议的，本文没有做任何谱系追踪或分选后的功能实验来证明"分泌 IL25 的那群细胞就是具有自我更新能力的那群细胞"。

更基本的问题是测量方式。IL25 是一个分泌型细胞因子，本文全部表达证据都是组织切片上的胞内染色与细胞裂解液的 western/qPCR。胞内信号强不等于分泌量大，而"cancer stem cells 分泌 IL25 作用于自身或邻近细胞"这一模型，需要培养基上清里的 IL25 定量（ELISA）与分选后各亚群的分泌比较。这两样都没有。

### 机制绕过了这个分子已知的受体

引言在引出这个受体时写 "as the receptor of IL25, IL-17RB was found to be a marker of colorectal CSCs"。这句话把 IL-17RB 同时定位成 IL25 的受体与 CRC 干细胞的标志，等于给出了一个现成的、可直接检验的机制假说：IL25 结合 IL-17RB 后维持干性。

全文的实验里没有出现 IL-17RB 三个字。既没有测 CRC 细胞系与类器官上的 IL-17RB 表达，也没有做受体阻断或敲低，机制直接从 IL25 跳到 p-AMPK 再到 GLI1（Fig. 6）。作者没有解释为什么绕开这个已知受体，也没有讨论 IL25 是否可能通过 IL-17RB 之外的途径（例如与 IL-17RB 形成异源二聚体后的信号）起作用。

这一跳跃使得"IL25 是 Hedgehog 通路的 endogenous agonist"这一提法在机制上悬空。细胞因子不是通路的激动剂，它必须先结合受体、经胞内信号传导才能影响下游；本文给出了"IL25 处理→p-AMPK 下降→GLI1 累积"的时间顺序（Fig. 6C），但没有给出受体到 AMPK 之间的任何一步。链条的中段是空的。

### 全身敲除无法区分细胞自主与微环境依赖，而这正是全文的关键归因

IL25KO 小鼠是全身敲除。AOM/DSS 模型中，IL25 的缺失同时作用于三类细胞：肿瘤细胞本身、浸润的免疫细胞（作者既往工作证明 IL25 通过诱导巨噬细胞分泌 CXCL10、通过 M2 极化促进肝癌与乳腺癌转移）、以及肠上皮与 tuft 细胞。

本文的在体表型有三种可能来源，而数据无法区分：肿瘤细胞失去自分泌的 IL25、微环境失去 IL25 导致的炎症减轻、或两者叠加。Fig. 2A 显示 IL25KO 小鼠体重下降更少、生存更好，这本身就是炎症负荷减轻的读数——如果 KO 小鼠的结肠炎更轻，那么后续更少的肿瘤完全可以用"炎症驱动减弱"解释，不需要任何"干细胞干性"机制。

作者在讨论里其实意识到了这个问题的一半，写了一段关于 BALB/c 与 C57BL/6J 免疫偏倚差异的讨论，用来解释本文结果与既往 BALB/c 研究不一致的原因。这段讨论承认了免疫背景决定表型，却没有反过来追问：既然表型由免疫背景决定，那么本文在 C57BL/6J 上看到的差异，究竟是肿瘤细胞内在的 GLI1 通路，还是整体炎症水平的差异？要回答，最少需要一组骨髓嵌合（WT 骨髓移植进 KO 或反之），或者 IL25 的条件性敲除。两组都没有做。而 Fig. 3 到 Fig. 6 的体外实验用的是重组 IL25 加细胞系，能证明细胞系对该因子有反应，但不能证明体内表型是由这条反应造成的。

### 化疗耐药的证据只有"更不敏感"，没有剂量-反应参数

摘要与讨论都使用了"oxaliplatin resistance"这个说法。实验读数包括：体外 HT-29 加 IL25 后对奥沙利铂"less sensitive"（Fig. S2D）、LoVo 敲低 IL25 后"more sensitive"（Fig. S2I）、在体 IL25KO 肿瘤对奥沙利铂反应更好（Fig. 2F–H）。

体外部分没有报告 IC50，没有给出完整的剂量-反应曲线与 Hill 斜率，只有"less sensitive"这一句定性描述。耐药研究里，IC50 的位移倍数与曲线形状是基本读数；没有它们，"耐药"与"增殖速度略慢导致的表观差异"无法区分——而 CCK-8 在 48 小时的读数恰恰会把增殖差异读成药物敏感性差异。

机制侧的证据是 ABCC2 与 ABCC5 的 mRNA 与蛋白上调（Fig. S2E、S2F），以及在 IL25 敲低细胞里的反向变化（Fig. S2G、S2H）。这两个都是药物外排泵，但本文没有任何外排功能的直接测量——没有 calcein-AM 或罗丹明蓄积实验，没有细胞内铂浓度测定。表达上调与外排增强之间隔着转运活性这一步，而这一步正是"ABC 转运体导致耐药"这个论断的核心。

在体的给药方案是 "oxaliplatin (5 mg/kg once a week …) for two weeks"，剂量与频次都低于临床方案（FOLFOX 中奥沙利铂为 85 mg/m² 每两周）。用一个亚治疗剂量的方案观察"化疗下肿瘤更少"，测到的可能是对低剂量应激的耐受差异，而不是临床意义上的耐药。

### 模型与人群之间的距离

AOM/DSS 是炎症驱动的原位结肠癌模型，16 周（112 天）完成从异常隐窝到腺瘤的全过程。人类 CRC 中，与 IBD 相关的结肠炎相关癌只占少数，绝大多数是散发性，从腺瘤到癌需要十年以上。本文的标题与摘要都用 "colitis-associated tumorigenesis" 限定了范围，这一点是诚实的；但摘要末句写 "Our results first demonstrated that IL25 … could be an important prognostic factor and therapeutic target for CRC"，把范围悄悄扩大到了全部 CRC。

预后部分的人体证据是 49 例单中心回顾性样本加一个 p = 0.1174 的外部数据集；治疗部分的人体证据不存在，只有小鼠模型加细胞系。从这两块到"CRC 的重要预后因素与治疗靶点"，中间隔着外部验证队列、多变量模型与至少一期临床前药效学。摘要的措辞把这个距离压缩掉了。

DeepSeek
