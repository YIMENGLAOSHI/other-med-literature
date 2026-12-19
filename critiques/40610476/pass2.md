# 通过重编程 IL-18 配体-受体互作抑制多种难治性恶性肿瘤小鼠模型（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-61439-0，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 胶质瘤的结论来自皮下接种的 GL261，而不是颅内肿瘤

Fig. 3 的 (e)、(f) 被用来支持 "malignant glioma" 这一瘤种，图注写 "Female C57BL/6 J or BALB/c mice … were implanted with B16F10 cells (a, b) EMT6 cells (c, d) GL261 cells (e, f)"，Methods 的统一接种方案是 "1 × 106 B16F10 cells, 1 × 106 EMT6 cells, 1 × 106 CT26 cells, 2 × 106 GL261 cells and 2 × 106 MC38 cells were inoculated subcutaneously in the right flank"。

GL261 是小鼠胶质瘤细胞系，但把它种在右侧腹壁皮下，长出来的是皮下肉瘤样包块，不是颅内胶质瘤。血脑屏障、脑内免疫豁免、脑膜淋巴引流与小胶质细胞的存在，恰恰是胶质瘤免疫治疗最重要的四个变量，而皮下模型把这四个变量全部去掉了。本文用这一组数据在摘要与讨论中支撑"M1-mutIL-18 对多种实体瘤有效，包括胶质瘤"，跨越的幅度大于数据能承载的范围。

同样的限制适用于其他四个模型：全部为皮下移植瘤，没有原位模型（没有肝内 CT26、没有肺内 B16、没有乳腺脂肪垫 EMT6）。对于一种以静脉给药、依赖病毒在肿瘤内复制与免疫细胞浸润为机制的疗法，原位部位的血管通透性、间质压力与免疫微环境都会显著改变药物分布。

### "治愈"与长期免疫记忆的证据缺一个关键对照

Fig. 3 的 (m) 到 (r) 是全文最有冲击力的一组：CT26 荷瘤小鼠在 M1-mutIL-18 治疗后获得完全缓解，随后在 126 天（同侧）、115 天（对侧）与 487 天（同侧）用两倍初始剂量再攻瘤，肿瘤未生长。

设计的方向是对的——同侧与对侧都做，可以排除局部因素；487 天的时间跨度在小鼠里接近终身，能说明记忆的持久性。缺的是两样。其一，分母：图注只写 "a−r the number of mice is shown in the figure"，没有给出每个再攻瘤组有多少只小鼠。能活到 487 天并接受再攻瘤的小鼠，本身是经过强烈筛选的幸存者，样本量很可能只有个位数；其二，对照：再攻瘤实验没有设"未治疗但肿瘤自行消退"或"治疗有效但未愈"的对照组，因此无法区分"免疫记忆"与"这批小鼠本身对 CT26 有固有抵抗"。

还有一处定义问题：全文反复使用 "cured"、"complete regression"、"complete response"，但没有给出操作性定义——肿瘤完全消失持续多少天、用什么方式确认（触诊、卡尺还是影像）、是否需要两次连续测量。对一个以"治愈"作为卖点的研究，这个词的定义应当写在 Methods 里。

### IL-18 通路的阻断实验缺席，mutIL-18 的优越性只在体外被解释

全文用 UV 灭活病毒、空载体病毒、单药病毒、蛋白联合四种对照，把"疗效来自病毒复制基础上的 IL-18 递送"这一层做得相当严密。但整条链路的核心节点——IL-18 受体——从未被阻断过。

没有抗 IL-18R1 抗体、没有 Il18r1 敲除小鼠、没有 IL-18 中和抗体，"疗效经由 IL-18R 发挥作用"这一句因此只能靠相关性支撑：M1 感染后 CD8 T 细胞的 Il18r1 与 Il18rap 上调（Fig. 1e–j），而 M1-mutIL-18 的效果优于 M1（Fig. 2i、2j）。这两条合起来仍然允许一个替代解释：mutIL-18 作为外源蛋白在肿瘤内高浓度存在，可能通过非 IL-18R 途径（例如与其他 IL-1 家族受体交叉）或纯粹作为炎症信号增强局部免疫。

mutIL-18 相对 wtIL-18 的优越性，全部依据是 Fig. 2f 的体外活性实验："Activity of wtIL-18 (4 ng/mL, total 1 ml) and mutIL-18 (4 ng/mL, total 1 ml) expressed by M1-wtIL-18 and M1-mutIL-18 after infecting B16F10 cells"。这里只有一个浓度、一个时间点，没有 IL-18BP 的浓度梯度，也没有血清（含内源 IL-18BP）存在下的比较。要证明"逃逸 IL-18BP"，最直接的做法是在体系中加入递增浓度的 IL-18BP，看 mutIL-18 的活性曲线是否平移；本文没有做。

### 人体数据是三条相关性，且方向与叙事存在张力

人体部分由三条组成：Fig. 1k 的 4 对 4 例 GBM 患者 oHSV-1 治疗后 IL-18R 变化；Fig. 1l 的 SKCM 患者 IL-18R 与 IL-18 表达与总生存的关系；Fig. 1m 的 TCGA 正常与肿瘤组织的表达比较。

三条都是相关性，且都指向"IL-18 通路高表达者预后更好"。这个方向本身支持"补充 IL-18"的策略，但它同时提示另一件事：IL-18 通路在人体肿瘤中并非普遍缺失，而是与免疫浸润程度共变。IL-18 高表达的肿瘤很可能本身就是"热"瘤，其良好预后未必由 IL-18 本身驱动。作者没有讨论这一混杂。

更值得注意的是 IL-18 的双面性。文献里 IL-18 既能增强 CD8 T 细胞与 NK 的细胞毒功能，也能诱导 PD-1 表达、促进 Treg 扩增与髓系抑制细胞的募集。本文的单细胞数据显示 M1-mutIL-18 组出现了显著的"耗竭"亚群（"exhausted CD8+ T cells being the dominant subset"），并观察到 Tox 在所有 CD8 亚群中升高、共抑制受体表达增加。作者把这解释为"双表型"（既耗竭又有细胞毒特征），这是一个合理的观察，但没有讨论另一个可能：持续的 IL-18 信号本身可能是驱动耗竭的因素之一。这一层讨论的缺席，使"IL-18 是纯粹的增效信号"这一前提没有被检验。

### 摘要里的"正反馈环路"没有对应的扰动实验

摘要写 "establishing a positive feedback loop"，指的是 DC 激活→CD8 T 细胞致敏与活化→TME 中 IL-18R+ CD8 T 细胞浸润→IFN-γ 产生→进一步放大。正文对应的数据是描述性的：DC 活化指标上调（Fig. 5、Fig. 6 相关部分）、CD8 浸润增加、IFN-γ 阳性比例升高。

要称其为环路，至少需要一个断环实验：阻断 IFN-γ（本文有 IFN-γ 抗体清除，Fig. 6d）后，IL-18R 在 CD8 T 细胞上的表达是否回落；或阻断 CD8 后，DC 的活化标志是否不再升高。Fig. 6 的清除实验只测了肿瘤生长，没有测这些中间节点是否随之改变。因此"正反馈环路"目前是一个由多个单向箭头拼起来的示意图，而不是被扰动验证过的回路。

### 安全性评估的深度与给药强度不匹配

安全性只有一条：Supplementary Fig. 8 的体重曲线与 "M1-mutIL-18 did not exhibit overt toxicity, and the body weight of the mice remained stable during therapy"。

给药强度是：1.5 × 10⁷ PFU 尾静脉连续 5 天，即一周内累计 7.5 × 10⁷ PFU。对一个静脉给药的溶瘤病毒，这个强度下最需要监测的是细胞因子释放（血清 IL-6、IFN-γ、TNF-α）、肝功能（ALT/AST）与血液学（淋巴细胞与中性粒细胞计数），以及主要器官的病理。IL-18 本身已知可引起发热、肝酶升高与低血压。本文一项都没有测。

考虑到作者在讨论中提到 M1 正在中国与日本开展一期临床试验（NCT06368921、NCT06046742），安全性的数据深度与转化主张之间的距离就更明显了：一篇提出"武装病毒 + 细胞因子"联合方案的论文，若不同时给出细胞因子风暴相关指标，读者无法判断该方案的治疗窗。

### 从鼠到人的两处种属差异没有被处理

第一处是病毒进入。M1 的肿瘤选择性依赖 "the high expression of the virus receptor Mxra8 and the downregulation of the antiviral factor Zinc finger protein (ZAP)"。本文没有测任何人体肿瘤的 Mxra8 或 ZAP 表达，也没有讨论人源肿瘤中这两个因子的分布是否与小鼠一致。

第二处是 IL-18BP。人血清中 IL-18BP 的浓度显著高于小鼠，且存在多种剪接异构体；"decoy-resistant"设计在人体中的必要性比在小鼠中更强，但同时也意味着人体内的基线 IL-18 生物利用度更低——本文的剂量（0.32 mg/kg 蛋白、或病毒表达的局部浓度）能否在人体达到有效暴露，没有做任何换算。

### 结论段的措辞与数据层级

讨论末段写 "These results highlight the importance of the IL-18 pathway in oncolytic virus therapy and implicate reprogramming ligand-receptor interaction as an effective strategy for immunotherapy"。前半句由本文数据支持；后半句是方法学主张，也在数据范围内。相对克制的部分是存在的——全文没有直接说"可用于临床"。

越界的地方集中在摘要：六个瘤种、五种模型全部是皮下移植瘤，"multiple advanced solid tumors" 与 "treatment-refractory" 这两个词在读者心里对应的是临床上的晚期难治肿瘤，而"PD-1 耐药"在本文里是由模型选择（作者称 EMT6、GL261、B16F10 为 "PD-1-resistant 'cold' tumor models"）定义的，不是由实际做过抗 PD-1 治疗无效所证明的。这一点在正文中也没有给出这些模型对 PD-1 抗体无应答的实测数据。

DeepSeek
