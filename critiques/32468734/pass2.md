# Gremlin1 对人尿源诱导多能干细胞向内皮祖细胞分化与扩增的阶段特异性调控（*Journal of Cellular and Molecular Medicine*，2020）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2020；DOI: 10.1111/jcmm.15433，PMC 正文 HTML）

## 第二遍：证据强度与外推边界

### "内皮祖细胞"这一身份只有表面标志支撑

全文用 CD34、CD31、VEGFR2、CD144 四个标志的共表达来定义 hUiPSC-EP，功能上只做了 Ac-LDL 摄取与 Matrigel 管腔形成。这三类证据都不足以确立"内皮"身份：CD34 是造血干/祖细胞标志，CD31 在血小板与部分白细胞上同样表达，Ac-LDL 摄取是巨噬细胞与内皮细胞共有的清道夫受体活性，而 Matrigel 上的索条样结构在没有管腔通透性与血流灌注的情况下也只能算形态学提示。领域内通常还要求 UEA-1 凝集素结合、vWF 或 eNOS 的胞内表达、以及体内血管生成实验（Matrigel plug、 hindlimb ischaemia 的灌注恢复）。本文一项体内实验都没有。所谓 "endothelial progenitors" 更稳妥的说法是"CD34⁺CD31⁺ 血管祖细胞样细胞"，而全文（包括标题与摘要）用的是前者。

### 治疗缺血病的结论没有一例动物数据

摘要与讨论反复提到 "a non‐invasive source of endothelial progenitors for the treatment of ischaemic diseases"、"afforded a novel strategy to improve stem cell‐based therapy for the ischaemic diseases"。全文没有任何动物实验：没有缺血模型、没有移植、没有血流灌注或血管密度的测量、没有致瘤性评估（iPSC 来源细胞必须评估残存多能性）。从"培养皿里 CD34/CD31 双阳性率从 24% 提高到 34%"到"可用于治疗缺血病"，中间隔着一整套临床前评价。作者在讨论里写 "the differentiation efficiency and the function of the hUiPSC‐EP were not satisfactory"，说明他们清楚现状，但摘要的措辞没有跟上这个认识。

### GREM1 是分泌蛋白，本文只测了细胞内的它

GREM1 属于 cystine-knot 分泌蛋白家族，其经典作用是分泌后与 BMP2/4/7 结合、阻止它们与受体结合。本文全部测量都在细胞裂解液与细胞上：WB 测细胞内 GREM1、qPCR 测 mRNA、IF 看细胞内的信号。若 GREM1 以分泌方式起作用，那么关键的变量是培养基中的 GREM1 浓度，而不是细胞内的蛋白量；而 siRNA 敲低细胞内表达与"分泌到培养基里的量下降"之间并非线性关系。要证明旁分泌/自分泌机制，至少需要：测条件培养基中的 GREM1（ELISA 或 WB）、用条件培养基转移实验、或用中和抗体阻断分泌型 GREM1。三条都没有做。这也解释了为什么"敲低"与"添加重组蛋白"会在 Stage 2 给出相反方向——两者作用的位置（胞内 vs 胞外）可能本来就不同，而作者把它们当成同一个变量的两个方向。

### "浓度必须精确"这一解释无法被检验

把 Stage 2 的矛盾解释为"GREM1 的浓度必须精确以维持 BMP4 与 VEGFR2 的平衡"，在概念上是合理的：BMP 拮抗剂的效应常常是非单调的。但文中只有一个重组蛋白浓度、没有剂量梯度、没有测量培养基中 GREM1 的实际浓度、没有测量内源 GREM1 的分泌量。"精确平衡"因此是一句无法证伪的补充说明，而不是一个被检验的机制。更麻烦的是，这句话被用来同时解释两个相反的结果：Stage 1 敲低促进分化，可以说是"解除抑制"；Stage 2 敲低抑制分化，可以说是"内源量恰到好处，少了不行"；Stage 2 添加抑制分化，可以说是"多了也不行"。同一套说辞可以解释任何方向的结果，这恰恰说明它没有预测力。

### BMP 通路的证据停留在"下游磷酸化下降"

`RESULTS` 写 "BMP4 and its downstream phospharated‐smad1/5/8 were down‐regulated"（"phospharated" 为拼写错误），这是加入重组 GREM1 后的 WB 结果。它能说明 GREM1 抑制了 BMP-SMAD 信号，方向与"GREM1 是 BMP 拮抗剂"一致。但全文没有做任何挽救实验：没有用外源 BMP4 逆转 GREM1 的效应，没有用 noggin 或 BMP 受体抑制剂作阳性对照，没有测 pSMAD1/5/8 的定量与统计（只有一句描述）。因此"GREM1 通过拮抗 BMP4 发挥作用"仍然是引用文献得出的推断，而不是本文证到的机制。同理，VEGFR2/Akt 与 VEGFR2/p42/44MAPK 那一支只有"加入 GREM1 后磷酸化升高"与"三种抑制剂部分逆转 Ki67 升高"两类证据，抑制剂各用一个浓度、只有 Ki67 一个读数，既没有剂量—反应，也没有排除抑制剂本身的细胞毒性。

### 一个自承的发现削弱了"扩增内皮祖细胞"的主张

`RESULTS` 写 "To clear if the proliferative cells were endothelial cells, CD144 staining was added. We found that GREM1 could increase the positive rates of Ki67 both in endothelial and non‐endothelial cells (Figure S4)"，讨论中进一步写 "This result suggested the non‐selective proliferation effect of GREM1"。这是一个诚实但致命的观察：如果 GREM1 让培养体系里所有细胞都增殖，那么"GREM1 扩增内皮祖细胞"就不是一个选择性效应，而是对整个培养物的促增殖；在未纯化的分化体系中，这甚至可能意味着未分化细胞或杂细胞被优先扩增——对 iPSC 来源的细胞产品而言，这是安全性层面的负面信号，而不是疗效证据。作者把它写成"future study"的方向，没有讨论其对结论的影响。

### 效率提升的幅度与稳健性

Stage 3 加入重组 GREM1 后，CD31/CD34 双阳性率从 24.17% 升到 34.52%，绝对提升约 10 个百分点；而在 Stage 1 与 Stage 2 加入则把效率压到 2.24% 与 8.85%，远低于未处理的对照。也就是说，同一个分子在三个时点中的两个会显著降低产率，只有一个时点能小幅提升。作为一种"提高分化效率"的策略，它的操作窗口极窄，且窗口的界定依赖上文提到的、本身就不一致的阶段划分。摘要写 "afforded a novel strategy to improve stem cell‐based therapy"，读者不会从这个描述里看到"两个时点会显著变差"这一信息。

### 与 hESC 的对照没有落到功能层面

方法里写四株细胞系（U1、U5、H1、H9），但所有功能实验的图注只标 "hUiPSC-EPs"。若 hESC 只做了标志物与 GREM1 表达曲线（Figure 1、Figure 2），没有做敲低与添加，那么本文无法回答一个关键问题：GREM1 的阶段特异性效应是 iPSC 特有的，还是所有多能干细胞共有的？标题与摘要强调的是"人尿源 iPSC"，而"尿源"这一来源本身是否影响 GREM1 的反应性，本文没有任何直接比较。

### 值得肯定的部分

本文的实验矩阵是完整的：两个阶段的敲低（本应是三个）、三个时点的重组蛋白添加、分化标志（CD34/CD31/VEGFR2/CD144）、功能指标（Ac-LDL、管腔形成）、增殖与凋亡（Ki67、细胞周期、PI/Annexin V）、信号通路（VEGFR2、Akt、p42/44 的磷酸化与三种抑制剂），几乎把一个细胞生物学故事需要的读数都做了。三阶段的设计思路（中胚层诱导—内皮诱导—扩增）也是该领域标准的做法，把它拆开来分别干预，在概念上有新意。作者还报告了一个对自己不利的结果（GREM1 对非内皮细胞也促增殖），没有把它藏起来，这一点值得肯定。

### 无法核实与外推限制

无法核实：功能实验用的是哪一株 hUiPSC；hESC 是否做了功能实验；重组 GREM1 的浓度与来源；培养基中 GREM1 的分泌量；BMP4 挽救实验是否存在；抑制剂的剂量—反应与细胞毒性；pSMAD1/5/8 的定量；管腔形成与 Ac-LDL 的计数方法；伦理审批与知情同意。

外推上应作三处收窄：一是从"CD34⁺CD31⁺ 细胞"到"内皮祖细胞"，缺体内血管生成与谱系追踪；二是从"培养皿里的双阳性率"到"治疗缺血病"，缺全部临床前评价；三是从"GREM1 在这一体系中的作用"到"GREM1 的一般规律"，缺剂量—反应与分泌型蛋白的直接测量。可以接受的外推是："在人尿源 iPSC 向内皮祖细胞样细胞分化的三阶段方案中，GREM1 的 mRNA 与蛋白随分化而上调；在第 2 或第 3 阶段用 siRNA 降低 GREM1 会减少 CD34⁺CD31⁺ 细胞比例、Ac-LDL 摄取与管腔形成，并降低增殖、增加凋亡；在第 3 阶段加入外源 GREM1 可提高双阳性率与 Ki67 阳性率，并伴随 VEGFR2、Akt 与 p42/44 的磷酸化升高"。

DeepSeek
