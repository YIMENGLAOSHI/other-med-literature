# 白花丹醌在体外与体内抑制视网膜色素上皮细胞的上皮-间质转化（*Medical Science Monitor*，2018）
证据基础：全文（*Medical Science Monitor*，2018；DOI: 10.12659/MSM.906265，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 起始状态已经是间质样，测的不是「阻断转化」而是「压低 α-SMA」

`## PLB modulated expression of EMT-related proteins and MMPs in RPE cells` 给出的基线值是 α-SMA「0.98 at base level」、ZO-1「0.39 at the basal line」。上皮标志物只有间质标志物的四成，这在判读上意味着对照组的细胞本身已经偏向间质表型。`## Rabbit RPE cell culture` 的做法是含 10% FBS 的 DMEM/F12 常规培养、汇合后传代，全篇没有 TGF-β1、TNF-α 或任何 EMT 诱导步骤，也没有先把细胞维持在低血清条件下建立上皮状态。换言之，实验的起点不是「上皮细胞」，而是一群在塑料皿与血清中已经自发去分化的 RPE 细胞。

这决定了结论的边界。在一个 α-SMA 已经接近饱和的体系里，药物处理只能让这个指标往下走，「下降」既可能是逆转，也可能是选择性富集了未去分化的亚群，还可能是整体蛋白合成受抑。要谈「抑制 EMT」，至少需要一个被诱导起来的转化过程（0 小时的 α-SMA 低、24 至 48 小时升高、给药组回落），或者一次双向验证（α-SMA 降的同时 E-cadherin 升）。文中两样都没有。`## Discussion` 提到 EMT 的标志物应包括「E-cadherin」「vimentin」与「fibronectin」，可这三项一个都没测，实际测的只有 α-SMA 与 ZO-1，其中一个还是非单调的。

### 机制链条从「MMP 蛋白减少」直接跳到「迁移与收缩减弱」，中间没有连接实验

本文的因果叙事是：PLB 降低 MMP-1、MMP-2 → 细胞外基质降解减少 → 运动与收缩能力下降 → 视网膜前膜形成受抑。这条链条上只有 Western blot 的条带灰度有直接数据，其余全是推断。MMP 的功能单位是酶活性，不是蛋白丰度；前酶（pro-MMP）在胶上显影并不代表有明胶降解能力，而全文没有明胶酶谱（zymography）、没有活性位点标记、没有 TIMP 的对照，也没有测过细胞外基质的实际降解量。

反向验证同样缺席。若 MMP 真是中介，用 MMP 抑制剂或 MMP-2 敲低应当能复现 PLB 的表型，外源补充 MMP 应当能取消 PLB 的效应；这两类 rescue 实验一个都没有。`## PLB modulated expression of EMT-related proteins and MMPs in RPE cells` 末尾写「Together with the data from our previous study, these results demonstrated a downregulating role in the MMPs expression of PLB in ARPE cells」，把一篇未在正文展示数据的既往研究拉进来共同支撑结论，读者无法核对该研究用的是同一种细胞、同一浓度区间、同一抗体。收缩实验本可以作为独立于细胞数的表型读数（`## PLB suppressed contractile ability of RPE cells` 中胶原基质「shrank to 26.0%, 40.1%, 56.9% and 77.1%」），但每孔铺的是 1×10^6 细胞，胶原收缩幅度与活细胞数量直接相关，缺少存活率标定后它同样无法把「收缩力下降」与「细胞少了」分开。

### 给药与造模同时进行，本质是预防，摘要与结论写成「预防与治疗」

`## Efficacy study` 的操作顺序是：先向玻璃体腔注入 0.1 mL C3F8，一周后再「co-injected with 2 x 10 5 RPE cells suspended in 0.1 mL platelet-rich plasma (PRP) and 0.1 mL balanced salt solution (BSS) of either 25 uM PLB in DMSO」，即细胞、富血小板血浆与药物在同一针里同时进入。这一时序下，药物在疾病过程的第 0 天就已在场，它阻断的是膜形成的起始，而不是在膜已形成后去逆转它。

摘要的结句是「PLB effectively inhibited the EMT of rabbit RPE cells in vitro and in the experimental PVR models」，`## Conclusions` 写「PLB may possess potential efficacy for prophylaxis and treatment of PVR」。prophylaxis 与 treatment 是两个不同强度的主张，本文的设计只能支持前者，而且是最宽松意义上的前者（与致病细胞同时给药）。真正接近临床的用法应当是：在膜形成后、或至少在细胞注入后若干天再给药，并证明已形成的膜发生退化。文中没有任何一个「延迟给药」组，因此 treatment 一词在全文找不到对应的实验。

### 硬终点的比例没有检验、没有区间，等级判定也没有盲法

`## Efficacy study` 的两个关键数字是「The incidence of tractional retinal detachments in PLB group versus the control group was: 20% versus 60% on day 14, and 30% versus 70% on day 21」。这是全文唯一接近临床结局的指标，却只给了两个点估计：没有检验方法，没有 95% 置信区间，没有风险比，也没有说明这四个百分比的分母（如第一遍所述，只有按每组 10 只才能整除）。在每组约 10 只的规模下，2/10 与 6/10 的差别、3/10 与 7/10 的差别都落在抽样波动可以覆盖的范围内；作者并未对这两个比例做任何推断，而是把「markedly lower」「prominently less severe」这类形容词放在它们前面。

等级判定本身的偏倚控制也不足。PVR 分级用 Fastenberg 0–5 级，属于主观有序评分；`## Efficacy study` 只交代「All examinations were accomplished by the same observers」，没有说观察者是否知道分组、是否有第二人独立判读、分歧如何裁定。玻璃体混浊、气体残留、出血都会影响间接检眼镜下的分级，而这些正是两组间可能不均衡的因素（对照组一只兔因「severe vitreous hemorrhage」被排除，本身提示两组出血风险可能不同）。排除发生在研究期间而非事前，排除理由与结局相关，属于典型的排除偏倚来源。

### 「宽安全窗」由 4 只眼、21 天、一个 ERG 指标支撑

摘要写「PLB exhibited a wide safety margin, indicating no evidence of causing retinal toxicity」，`## Discussion` 进一步写「no evidence of toxicity has been observed in rabbit eyes given either 25 or 50 uM PLB injection, suggesting PLB had a wide safety margin」。支撑这一判断的数据是：12 只眼分三组，每组 4 只，观察至第 21 天，指标为暗适应 ERG 的最大 b 波振幅（以右/左眼比值表示），外加一张 50 μM 组的 H&E 图。

细节上有几处让这个结论站不住。其一，50 μM 组的 b 波比值轨迹是「declined from 1.07 to 1.01 on day 3, transiently increased to 1.03 on day 7, thereafter declined to 0.94 on day 14 and at last 0.95 on day 21」，是全文唯一出现持续下行的组；作者以「These numbers were not significantly different compared to control group (DMSO group)」收尾，却没有给出所用的检验与 P 值。其二，比值法用对侧眼作分母，若 PLB 经睫状体扩散到对侧眼（小分子、双侧循环），两侧同时受影响会让比值趋近 1，从而系统性地掩盖毒性。其三，b 波只反映光感受器与 ON 双极细胞的外层通路，对 ganglion cell、Müller 细胞与微血管没有覆盖；没有 a 波、没有振荡电位、没有视网膜电图以外的功能检查。其四，作者自己在局限段写「some aspects of toxicity may take longer to present」，等于承认 21 天不足以下安全结论，却在摘要里用了 wide safety margin。

### 单一剂量、无剂量桥、无人体验证，外推距离被压缩成一句话

体内只用了一个浓度（25 μM），而体外显示效应随浓度上升（5 μM 时 α-SMA 的 p 为 0.104，25 μM 时才 0.000，MMP-1 从 69.4% 降到 26.7%）。单一剂量意味着体内实验无法检验「浓度依赖」这一体外核心发现，也无法确定 25 μM 是接近最大效应还是仅在其下方。

体外与体内之间还有一层量纲问题：0.1 mL 的 25 μM 溶液注入兔眼后，要与 0.1 mL PRP、0.1 mL BSS 及玻璃体腔内容物混合，实际作用于细胞的浓度必然低于 25 μM，而文中从未给出注入后的终浓度、玻璃体体积或药物半衰期。于是「体外 15–25 μM 有效」与「体内 25 μM 有效」这两句话之间没有可换算的桥，读者无法判断体内实验是否在有效浓度区间内。

最后是物种与模型。兔的玻璃体体积、房水循环与蛋白结合与人不同；更重要的是造模方式——C3F8 气体压缩玻璃体、再注入 2×10^5 细胞与富血小板血浆，是一个高度加速的「细胞注射」模型，与临床 PVR 常见的孔源性视网膜脱离术后、由血-视网膜屏障破坏缓慢启动的过程在时间尺度上差一个量级。观察窗只有 21 天，而临床 PVR 可在数月内演进。作者在局限段承认了「in a real retina detached eye, the retina and cells are already impaired」「We only used RPE cells in this experiment, excluding the action and interference of other cells」，这两条自陈是诚实的；未被承认的是模型的时间尺度、单一剂量与上述剂量桥的缺失。

### 无法核实（需补充材料）

PLB 是否在人 RPE 或 ARPE-19 上重复过（正文只有一处「ARPE cells」的提法，无培养描述）；富血小板血浆的制备方法与血小板计数；C3F8 注入后玻璃体压缩程度与气体残留时间的记录；两组在注射前的基线眼底与 ERG 是否可比；21 天观察期内每只兔的 PVR 分级原始记录；被排除的两只兔的分组归属；OCT 与 B 超图像的判读者与判读标准；PLB 在玻璃体内的浓度-时间曲线；对侧眼是否检测到药物。以上均无法从正文核实。

DeepSeek
