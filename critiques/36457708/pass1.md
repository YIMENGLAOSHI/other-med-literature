# 帕纳替尼通过抑制脂肪组织巨噬细胞炎症调节肥胖小鼠的代谢表型（*Frontiers in Pharmacology*，2022）
证据基础：全文（*Frontiers in Pharmacology*，2022；DOI: 10.3389/fphar.2022.1040999，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 摘要与引言里的"高脂饮食"在方法里根本不存在

摘要写「ponatinib treatment remarkably ameliorated high fat diet-induced hyperlipidemia」，引言写「we observed that ponatinib is effective to ameliorate high-fat diet (HFD)-induced hyperlipidemia and NAFLD in leptin-deficient obesity mice model」，讨论末尾又把高脂饮食列为"今后的选择"：「For further study, high fat diet (HFD) or methionine choline deficiency (MCD) models could be appropriate options」。而「Animal study」一节的实际处置是：6 周龄 ob/ob 小鼠及其同窝瘦鼠，适应两周后分四组，每组 5 只，帕纳替尼 5 mg/kg 溶于 25 mM 柠檬酸缓冲液（pH 2.75）灌胃 8 周，对照组给缓冲液。全文没有任何一处提到高脂饲料、饲料配方或进食量。也就是说，摘要与引言把模型的来源写错了，而这个错误不是笔误级别：ob/ob 小鼠在普通饲料下即可自发脂肪变与高胰岛素血症，与高脂饮食诱导的肥胖在炎症时相、脂肪组织重塑方式与肝脏病理上并不等价。读者据摘要会以为这是一项高脂饮食模型的研究，据方法则会得到一个完全不同的模型。摘要、引言、方法三处对同一实验的描述互斥，而摘要恰恰是多数读者唯一会读的部分。

### 体外实验的药物浓度从头到尾没有出现

这是本文最影响复现的缺口。LO2 肝细胞与 FFA 共处理、3T3-L1 诱导分化、BMDM 极化和共培养四套体系里都用到帕纳替尼，但「Cell culture and cell differentiation」「Co-culture of 3T3 and bone marrow-derived macrophages cells」两节只写「treated with corresponding reagents such as ponatinib and FFA for 48 h」，Figure 6、Figure 7、Figure 8 的图注一律写「administrated with ponatinib or vehicle」，没有一处给出浓度、溶剂（DMSO 终浓度）、预处理时长或剂量—反应关系。没有浓度就无法判断这些体外结论对应的暴露水平：帕纳替尼对 Fgr、Hck、Lyn 的 IC50 在纳摩尔级，对 Abl 亦在个位数纳摩尔，若实验用的是微摩尔浓度，"靶点特异性"这一说法立刻失效；若用的是纳摩尔浓度，则需要说明是否接近体内可达浓度。全文也没有任何药代动力学数据——没有血浆药物浓度、没有脂肪组织内浓度、没有靶点占据（如 p-CRKL 或 p-ABL）读数。5 mg/kg 灌胃 8 周这一剂量能否在脂肪组织中达到抑制 Fgr/Hck 的水平，读者无从判断。对一篇以"多靶点酪氨酸激酶抑制剂的新治疗功能"为卖点的药理学论文，剂量与暴露是核心变量，缺失使整条"药物—靶点—细胞—表型"的链条在定量层面是空的。

### 四组各 5 只，随机化与盲法只有一句自述

「Animal study」写「Different groups were allocated in a randomized manner and investigators were blinded to the allocation of different groups when doing outcome evaluations. Sample size was determined by pilot experiments and exact n-numbers were shown in the respective figure legend」。三句话都没有落到可核查的层面：随机化的方法（区组、编号、抽签还是按体重分层）没有写；盲法覆盖了哪些终点（体重、血糖、组织学评分、western 定量）没有写；"pilot experiments"给出的效应量、标准差与检验效能一概没有，读者无法反推 5 只/组是否足以检出文中报告的差异。考虑到 Figure 1B 的体重曲线是每周测量、Figure 1G–J 的 GTT/ITT 是重复测量，5 只/组的样本量在多时间点重复测量的设计中尤其吃紧，而图注对这些曲线只给「n = 5」，没有给各时间点的脱落数。全文也没有报告是否有动物被剔除、剔除原因与剔除时点。

### FFA 混合液的配制与"生理暴露"之间隔着 BSA 浓度这一关

「Preparation of free fatty acid mixture solution」写：油酸钠与棕榈酸钠各配 10 mM 母液，与无脂肪酸 BSA 混合后用培养基稀释、盐酸调 pH 至 7.1，终浓度为「0.66 mM Oleate, 0.33 mM Palmitate and 1% BSA」，并以 1% BSA 作空白对照。这里有两个需要交代而未交代的点。其一，1% BSA 的脂肪酸结合容量远高于 1 mM 总脂肪酸，实际游离（未结合）脂肪酸浓度远低于名义浓度，而细胞摄取与 TLR4 激活取决于游离部分；不报告游离脂肪酸的计算或实测值，"FFA 诱导的炎症"这一刺激强度就无法在不同实验室之间比较。其二，油酸与棕榈酸的比例为 2:1，而肥胖人群脂肪组织释放的游离脂肪酸以油酸为主、棕榈酸占比更低，且血清白蛋白浓度在体内约为 4%，与 1% 相差四倍；体外刺激与体内暴露的对应关系因此没有建立。方法还写「the pH value was adjusted to 7.1 with hydrochloric acid」，而培养基的碳酸氢盐缓冲体系在调 pH 后是否重新平衡 CO₂ 未作说明。

### 胰岛素敏感性只有整体读数，没有组织层面的信号证据

在体部分测了空腹与随机血糖、空腹血清胰岛素、HOMA-IR、GTT 与 ITT，GTT 用 1 g/kg 葡萄糖腹腔注射、ITT 用 0.75 U/kg 人胰岛素腹腔注射，各测 0、15、30、60、120 分钟。这套读数的共同问题是都停留在整体水平：没有高胰岛素—正葡萄糖钳夹（金标准），没有同位素示踪测肝糖输出，也没有在体组织层面的胰岛素信号（肝、肌肉、脂肪组织的 p-Akt）。而本文的核心主张恰恰是"脂肪组织功能被保留"，要支撑这一点，最直接的证据是脂肪组织在体胰岛素刺激后的 p-Akt 或葡萄糖摄取，本文只在离体 3T3-L1 与共培养体系里测了 p-IRβ、p-IRS1、p-Akt。另一个技术细节是 HOMA-IR：文中给出数值却未给公式，也未说明用的是空腹胰岛素（μU/mL）与空腹血糖（mmol/L）的哪一种单位组合，不同单位下同一公式会给出量级不同的结果。

### 无法核实（需补充材料）

帕纳替尼在体外实验中的浓度、溶剂与预处理时长；灌胃后血浆与脂肪组织的药物浓度及靶点占据证据；饲料配方（是否为普通饲料）、进食量与体成分（脂肪质量、瘦质量）；随机化的具体方法与盲法覆盖的终点；pilot 实验的效应量与样本量依据；各时间点的动物脱落数；HOMA-IR 的计算公式与单位；BMDM 供体小鼠的只数与周龄分布；是否在体测过脂肪组织或肝脏的胰岛素信号。以上正文与图注均未提供，本批判无法核实。

DeepSeek
