# 杏仁核 mGluR5 调控恐惧记忆泛化（*Frontiers in behavioral neuroscience*，2023）
证据基础：全文（*Frontiers in behavioral neuroscience*，2023；DOI: 10.3389/fnbeh.2023.1072642，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要的两个方向与结果段正好相反

摘要在 Results 段写："Inhibition of mGluR5 impaired fear memory generalization induced by strong-shock fear conditioning, but the generalization level induced by weak-shock training was enhanced."

`3.6` 的原话是："MPEP injection could significantly diminish fear response to CS- with an increase in DI after WS CFC training, indicating fear generalization level was decreased (Figure 6E). When SS was presented as unconditional stress, the fear response to CS- of the MPEP group was contrarily increased with decreased DI, suggesting that fear generalization was enhanced (Figure 6F)."

逐条对照：弱应激组，结果段说泛化"decreased"，摘要说"enhanced"；强应激组，结果段说泛化"enhanced"，摘要说"impaired"。两处全部反向。若"impaired"被理解为"受损/减弱"，则摘要把两个结论都写反了；若被理解为"损害了泛化能力"，措辞又与"enhanced"无法并存。这是全文最核心的行为结果，摘要与正文在此不兼容，读者读完摘要得到的印象与读完结果段得到的印象相反。

### 判别指数的定义公式在正文里不存在

`2.3.1` 写"The discrimination index (DI) was calculated for evaluating the level of fear generalization. For individual animal, it was defined as:"，然后是冒号、换段，直接进入 `2.3.2. Open field test (OFT)`。

公式不在文本中。读者只能从结果的方向反推：`3.1` 写"the DI of the SS group was significantly lower compared to the WS group"并且结论是 SS 组泛化更强，因此 DI 越低泛化越强。但这是推断，不是原文。DI 是全文七个主图里有五个要报告的指标，定义缺失意味着这些数字无法被任何人复算。

### 图注里有一个不可能的 P 值

Fig. 5D 的图注是"(4 mice in each group, one-way ANOVA, mGluR5-dimer, F2,9 = 0.04079, p = 0.9602; mGluR5-monomer, F2,9 = 0.8303, p = 0.4667, p-CaMKII F2,9 = 1.729, p = 2315)"。

"p = 2315"不可能是 P 值（P 的取值在 0 与 1 之间），很可能是 0.2315 漏了小数点。同一句里还混着两种写法：前两个指标只给 F 与 p，第三个指标连 F 与 p 之间都没有逗号。这类错误在全文出现不止一处（`3.4` 的"p[Control vs SS] = 0.4347"与"*p[Control vs SS] = 0.024"是另一次），说明统计量是手工录入而没有经过校对。

### 讨论里有四处主语缺失，位置上是删掉的引文

`4. Discussion` 出现多个缺少主语的句子："found that CHX only inhibited high-intensity stress-triggered conditioned fear, but CHX had no effect on low-intensity shock-triggered conditioned fear responses"；"found that systematic administration of MPEP 60 min prior to conditioned fear memory training inhibited the formation of conditioned fear memory"；"However, observed the presence of mGluR5 monomers in adult brains"；"Interestingly, the results from support that mGluR5 on the endoplasmic reticulum and nuclear membrane surface can perform its specific functions through intracellular signaling pathways"。

每一句的开头都像是原本有一个作者名或"某研究"，在定稿过程中被删掉了。这四处恰好都是与既有文献对话的关键位置：第一处是 CHX 的剂量与强度依赖性，第二处是系统给药与颅内给药的差异，第三处是 mGluR5 单体的存在，第四处是胞内受体的功能。引文缺失使读者无法判断这些说法是本文的发现还是他人的结论——尤其第二处，它正是本文用来解释"为什么我们的 MPEP 结果与文献相反"的唯一论据。

### 缩写、术语与拼写

`1. Introduction` 写"induces long-term potential (LTP) production"（应为 long-term potentiation），"activating protein lipase C (PLC)"（应为 phospholipase C），"a positive mutagen of mGluR5"（mutagen 是诱变剂，此处应为 positive allosteric modulator），"the infralimbic amygdala (IL)"（infralimbic 是前额叶的一个亚区，不是杏仁核的一部分）。

方法段有"Brian slices (thickness of each slice was 40 μm)"（Brain）、"Alexa Flour 555"（Fluor）、"50 mM Tri-HCl [pH 6.8]"（Tris-HCl）、"separated at 80°CV for 2 h on ice"（80 V）、"C57BL6"（C57BL/6）、"systematic administration"（systemic）、"PCK-α"（PKC-α）、"Turkey's multiple comparison"（Tukey's）。同一组造模条件在方法、图注与正文里还被写成三种名字：`2.3.1` 的"Cued fear conditioning (CFC)"、图注里的"fear conditioning training"、以及 `3.1` 的"During CFC training"。

这些不是单纯的校对问题。其中三处会直接影响复现：running buffer 的电压写成"80°CV"意味着条件无法照做；"positive mutagen"会让读者以为本文讨论的是基因诱变；"infralimbic amygdala"会让读者把 IL 的文献与杏仁核的文献混起来。

### 摘要的方法段三句话，没有物种、剂量与例数

摘要的 Methods 段全部内容是："Foot shocks and tones were given as unconditioned stress and conditioned stress, respectively for fear conditioning training. Immunofluorescence staining, western blotting and qPCR were performed to determine the expression of different genes in amygdala of mice after fear conditioning training. Cycloheximide was used as a protein synthesis inhibitor and 2-methyl-6-phenylethynyl-pyridine was injected for mGluR5 inhibition."

三句话里，物种直到第二句才出现（mice），没有品系、周龄、性别；没有电击强度（0.4 与 1.2 mA 这个决定全文分组的参数不在摘要）；没有 MPEP 与 CHX 的剂量与给药途径（"was injected" 是颅内还是腹腔，摘要读不出来）；没有 hM4Di 与 CNO 这一整组实验。而摘要的结果段却报告了"Impaired fear memory generalization"与"enhanced"这两个方向相反的行为结论。读者仅凭摘要，既无法判断证据来自多少只动物，也无法判断给药是否足以抑制靶点。

同一份摘要还有一处术语漂移：正文一律用缩写"MPEP"，摘要里却只出现全称"2-methyl-6-phenylethynyl-pyridine"，且不给缩写，读者在正文里要重新建立对应关系；而 hM4Di 这一整组实验在摘要中从未提及，正文却用一整节（`3.3`）来论证"抑制杏仁核只损害记忆强度、不影响泛化"。

### 伦理、随机化、盲法与样本量

伦理声明出现两次且指向两个不同机构：`2.1. Animals` 写"approved by the Ethics Committee of Sun Yat-sen University School of Medicine, Sun Yat-sen University"，文末的 Ethics statement 写"reviewed and approved by the Institutional Animal Care and Use Committee, Sun Yat-sen University"。两处都没有批号。

全文没有随机化声明（只在 `3.5` 写"mice were randomly divided into three groups"），没有盲法声明（c-Fos 计数由 ImageJ 完成，但谁计数、是否盲于分组未说），没有样本量估算依据，没有排除标准，没有动物死亡或脱落报告。ARRIVE 清单要求的条目大部分缺失。

值得肯定的是数据可得性：`Data availability statement` 给出了 figshare 的具体 DOI（10.6084/m9.figshare.21638084），这在同类论文里并不常见，至少原始数据有据可查。但正文没有任何资助声明，而 Fig. 5A 的引物序列被放在"Supplementary Table 1"，正文无法核对；补充图（1、2、3）也只给出链接，正文对 Supplementary Figure 3A 的注射范式没有任何文字描述。

### 图注的功能被统计量淹没了

七个主图的图注几乎全部由括号里的检验堆成。Fig. 1D 的一段是"*p5[Control vs SS] = 0.0131, *p6[Control vs SS] = 0.0125, **p7[Control vs WS] = 0.0022, ***p7[Control vs SS] = 0.0001, **p8[Control vs SS] = 0.0066, *p9[Control vs SS] = 0.0227"——读者要先猜"p5""p6"指的是第几次 CS− 试次，才知道这些数字在说什么。

图注里没有一句说明误差棒代表什么（正文 `2.8` 写"mean and SEM"，但图注未重复）、没有说明每组实际动物数（Fig. 1 与 Fig. 2 的数字互相矛盾）、没有说明叠加的是个体数据还是均值。这些是图注的基本功能，被统计量挤掉了。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，*Frontiers in behavioral neuroscience* 采用何种评审模式（该刊通常署名评审人）在文本中查不到交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.3389/fnbeh.2023.1072642、figshare 数据 DOI 10.6084/m9.figshare.21638084 与补充材料链接；伦理批号与资助来源均无法核实。

DeepSeek
