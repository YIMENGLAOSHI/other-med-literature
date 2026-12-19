# 突触稳态短暂借用 Hebbian 机制以产生对失活的多相响应（*Cell Reports*，2024）
证据基础：全文（*Cell Reports*，2024；DOI: 10.1016/j.celrep.2024.113839，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 摘要说"重建"，方法补充说"无法拟合"

摘要写 "Our quantitative model of these enzymes reconstructs the unexpected dynamics of homeostatic scaling and reveals how synapses can efficiently safeguard future capacity for synaptic plasticity"。"Quantitative" 与 "reconstructs" 两个词共同承诺了一件事：模型能把观测到的时间过程算出来。而标题为 "Model supplement" 的一节写的是 "we were unable to directly fit the timecourse of the model to the experimental data"，理由也给了："fitting the exact dynamics is highly sensitive to overfitting"。两句并不必然矛盾——模型可以不做逐点拟合、仍复现定性动力学——但摘要与正文之间缺少那句必要的过渡：模型的参数是选定的，复现的是"峰的存在与大致位置"，不是逐点曲线。读者若只读摘要，会得到一个比实际更强的印象。这类"摘要强于正文"的落差在建模论文里很常见，也最容易在二次引用中被放大。

### 记录液里的 TTX 浓度比慢性处理高一千倍

"Electrophysiological recordings and analysis" 一节的记录液配方写 "Recordings were performed at 33°C in 4K Tyrode's solution: NaCl 150mM, KCl 4mM, HEPES 10mM, Glucose 10mM, MgCl2 2mM, CaCl2 2mM, at 7.40 pH, with 1mM tetrodotoxin (TTX, Alomone Labs)"，而慢性处理浓度在 "Primary cortical culturing" 一节写为 "TTX (Alomone): 1μM"。1 mM 是 1 μM 的一千倍，远超常规用量的任何合理区间（记录液中通常 0.5–1 μM 即可完全阻断钠通道）。这几乎肯定是一处单位错误，但它出现在方法的关键参数上：读者若照抄"1 mM"，实验成本与试剂用量会完全不同；若实际用了 1 mM，则高渗与杂质效应又可能影响记录。同一段里还有 "neurons clamped at —65mV" 用长破折号代负号、pH 写成 "at 7.40 pH" 这样的排版痕迹，说明方法段的校对不充分。

### 排除标准写成了电流钳的指标

同一节写 "Recorded neurons were rejected if they did not meet the following criteria: Vrest < —50mV, Raccess < 20 MΩ with <33% change throughout the recording, and >900μs membrane decay constant"。在电压钳下不存在"静息膜电位"这一读数，可测的是保持电流（Ihold）；"Vrest" 出现在电压钳的排除标准里，要么是作者意指"在电流钳下先测静息电位再转电压钳"，要么是术语误用。无论是哪一种，读者都无法据此复现筛选流程。多数电生理论文会把这类标准写成"series resistance < 20 MΩ 且变化 < 20%""输入电阻 > 100 MΩ"等可直接核对的量，本文的门槛值（33%、900 μs）看似精确，却因为指标命名不当而失去可操作性。

### 数据可得性的四句话互相重复且有一句语法不通

"Data and code availability" 一节共四句：第一句 "All data reported in this paper will be shared by the lead contact upon request"；第二句 "All experimental data and analysis code and has been deposited on OSF and is publicly available on date of publication"；第三句关于建模代码存于 GitHub；第四句 "Any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request"。第一句与第二句在"是否已公开"上彼此冲突：一边说"应索取"，一边说"已存入 OSF 并公开"。第二句还多出一个 "and"（"analysis code and has been deposited"），语法不通。对一篇把"分析代码与数据全部公开"作为可信度支柱的论文，这段话本应写得最清楚。值得肯定的是，公开的承诺本身是明确的，且给出了 OSF 与 GitHub 两条路径，比只有一句"向通讯作者索取"的论文好得多。

### 五个词描述同一个现象，没有一处给出定义

全文交替使用 "non-monotonic"、"multiphasic"、"fluctuating"、"near-oscillatory"、"oscillatory" 来描述 TTX 引起的时程。这五个词在动力系统里含义不同：非单调只要求方向改变一次，多相要求存在可分辨的若干阶段，振荡则要求重复的周期性。作者没有在任何一处界定自己用哪个词对应哪一级证据强度，于是同一个现象在摘要里是 "fluctuating"、在讨论里是 "oscillation"、在小标题里是 "non-monotonic"。这种术语漂移会让读者在不经意间接受一个比数据更强的表述。若要严格，应当把"两个峰、未见第三峰"这一事实固定为术语（例如"双相/多相"），把"振荡"留给有周期性检验的结果。

### 修辞密度偏高

摘要第二句起用了 "Surprisingly, we find that..."，"RESULTS" 首段又写 "To the contrary, the increase in mEPSC amplitude was strikingly non-monotonic"，"GluA1-containing CPARs..." 一节写 "We confirmed that at time points of highest amplitude and fastest decay, mEPSCs were CPAR dominated"。三次"意外"的叙述在同一篇里出现，本身不算问题，但当"意外"成为主要的论证语气时，读者会较少去追问：先前的文献是否真的都报告了单调上调？作者确实引了经典的 scaling 文献（Turrigiano 等），但"预期单调"这一前提在文中是以 "Based on previous reports, we expected that..." 一句带过的，没有具体说明哪些报道、在何种制备与时间尺度上给出单调结论。把"既有共识"设成一个稻草人，再以"意外"抬高发现的新颖度，是这类论文常见的修辞结构。

### 结构与规范：STAR Methods 齐全，但缺两块

正面看，本文的 STAR 结构（RESOURCE AVAILABILITY、EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS、METHOD DETAILS、QUANTIFICATION AND STATISTICAL ANALYSIS）完整，动物品系来源、基因型鉴定、培养密度、抗体稀释、成像参数、统计软件版本都写到可操作的程度；"Limitations of the study" 单独成节，"Model supplement" 里列了五条模型简化，并主动承认无法直接拟合。这些是加分项。

缺的两块：一是基金与作者贡献。抽取文本中没有 funding 与 author contributions 段，只有 "DECLARATION OF INTERESTS"（声明无竞争利益）。Cell Reports 的体例通常要求这两项，若原刊有而本文本无，属抽取缺失；若无，则是报告缺项。二是在体实验的任何痕迹——这一点作者已在局限中承认，但结构上仍值得记一笔：全文没有一例脑片、没有一例在体记录，全部结论来自分散培养。对一篇标题为 "Synaptic homeostasis"、讨论延伸到睡眠与自闭症的论文，这个证据层级应当在摘要里就标出，而不是留到讨论末尾。

### 数学符号在正文中整体丢失

"Integrating negative and positive feedback..." 一节的方程描述读起来是断的："In the model, postsynaptic Ca2+ is determined by the presynaptic quantal rate, , via the equation where is the log concentration of postsynaptic Ca2+ available to be bound to CaM; in linear units, is a baseline level of Ca2+, is the maximal Ca2+ per quantal rate through CPARs..."。所有变量符号都是空白，读者只能靠上下文猜哪个空格代表 CaN、哪个代表 CaMKII。这几乎肯定是文本抽取时公式对象丢失所致，不应算作作者的写作问题；但它带来的后果是实质性的：本批判无法核对模型的方程形式与参数，也就无法判断"四个动态变量、三个时间常数"的设定是否自洽。任何要复现该模型的人，都必须回到出版方 PDF 或 OSF 上的代码。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，非出版方 PDF 排版版，因而没有页码、没有期刊页眉页脚，无法凭版式判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊的同行评审模式（开放评审、单盲或双盲），也未附评审历史、审稿意见或作者回复，评审强度无法核实。文中未见预印本声明、勘误或版本更新说明；考虑到本文的模型补充与代码均已公开，若后续有更正通常会体现在 OSF 或 GitHub 上，而本批判所据文本无法反映这类更新，故此项无法核实。可确认的是文章具备利益冲突声明、数据与代码可得性声明及 STAR Methods 全套要素，构成正式发表版本的常规结构。

DeepSeek
