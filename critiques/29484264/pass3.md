# 普萘洛尔可诱导大鼠出现类创伤后应激障碍的记忆损害（*Brain and Behavior*，2018）
证据基础：全文（*Brain and Behavior*，2018；DOI: 10.1002/brb3.905，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 全文没有 ARRIVE 或任何动物研究报告清单的声明

正文结构齐备（Abstract、INTRODUCTION、MATERIALS AND METHODS、RESULTS、DISCUSSION、CONCLUSIONS、FINANCIAL DISCLOSURES），但通读不见 ARRIVE、 randomization、sample size calculation、humane endpoint 等字样。随机化只在结果里以分组事实出现，未见"如何把动物分配到溶媒组与各剂量组"的描述；给药顺序、笼位、实验批次均未交代。盲法只有一句，且限于免疫组化："The experimenter was blinded to the experimental group"。行为评分由 "Graphic State" 软件自动完成，但冻结的判定阈值、采样窗、运动伪影处理都未写，等于把唯一的主观环节交给了未公开参数的软件。以 2018 年 *Brain and Behavior* 的投稿要求衡量，这些不是可选项。

### 电击强度的取值在方法与结果之间不一致

方法写 "two foot shocks (ranging from 0.6 to 1.4 mA for 3 s)"，结果同一实验却写 "animals received foot shocks of different intensities (ranging from 0 to 1.4 mA)"。两处下限一个是 0.6、一个是 0；图注只标出 "compared with 0.6 mA" 与 "compared with 1.2 mA"，自由度 F 3,22 指向四组，但四组的取值除 0.6、1.2、1.4 外还有一组始终没有写明。这直接关系到"1.4 mA 为最优强度"的判断能否被复现：读者不知道梯度是 0/0.6/1.2/1.4 还是 0.6/1.0/1.2/1.4。

### 图注只写星号，不写检验

Figure 3b,c 的图注为 "Western blot analyses of the expression of the c‑Fos protein were performed. ** p < .01, propranolol versus vehicle (n = 5–6 per group)"，没有说明是 t 检验还是 ANOVA 后事后比较；Figure 5a,b 同样只有 "**p < .01 compared with the vehicle"，而正文对该图报的是 "individual t tests" 与 F 值并用。Figure 2b 的三个符号（\*\*、##、°）分别对应什么比较，只能从图注一句 "° p < .05, 5 μg versus 1.25 μg" 反推。跨图符号体系也不统一：Figure 1b 用 \*\* 与 #，Figure 6a 用 \*、\*\*、#、## 四种。图注自明性不足，读者离开正文就无法读图。

### 数值排版与文字层面的错漏

可核对的排版问题包括："F 3, 22 = 7.325"、"F 3,19 = 17. 863"、"t (4) = 2. 282"、"p < 0001"（应为 p < .0001）、"F 2,15 = 20.211, p < 0001" 中小数点缺失。文字层面有 "we did not observed differences"（时态与形态错误）、"a core symptom of PTSE"（应为 PTSD）、"the plasm NE and epinephrine levels"（应为 plasma）、"may diffuse into the dental gyrus"（应为 dentate gyrus）、"blood–brain–barrier"（连字符误用）。这些单看是笔误，合起来说明全文未经过一次完整校对；对一篇结论依赖精确剂量与 p 值的药理学论文，连 F 与 p 的排版都错位，读者有理由要求作者逐条核对原始输出。

### 单位与缩写

NE 与肾上腺素的结果全部以 "percent of baseline 100%" 呈现，没有绝对浓度（如 pg/mL 或 pg/mg protein），也没有说明海马匀浆是否按蛋白量标化；ELISA 只给了厂商（Abnova），未给检测限、稀释倍数与批间/批内变异。c‑Fos 给的是 "the number of c‑Fos‑immunopositive cells per mm²"，但切片厚度（20 μm）与计数是否做体积校正未交代。dHPC、mPFC、BLA、DG、CA1、CA3 在首次出现时均有展开，这一点合格；但 "PTSD‑like memory impairments" 这一核心术语自始至终没有给出操作定义式的一句话界定，只在结果中分散描述。

### 补充材料与数据可得性

正文末尾有 "Supporting information" 一行，其后没有任何条目，而正文却三处指向图 S1、S2、S3（听觉分辨、旷场、c‑Fos 代表性照片）。也就是说，支撑"正常大鼠能分辨 1 与 2 kHz"以及"各组运动量无差异"这两个关键排除性证据的图，在本批判所据的文本中不可见。全文无数据可得性声明、无代码、无原始数据存放地址；只有 "FINANCIAL DISCLOSURES" 一段写 "The authors have no competing financial interests to declare"，没有基金来源、没有作者贡献、没有致谢。动物伦理只写 "approved by the Animal Care and Use Committee of Sun Yat‑Sen University"，无批号。

### 摘要与正文覆盖的实验不对应

摘要的 Methods 只写 "various doses of the β‑adrenoceptor antagonist propranolol were systemically or bilaterally injected into the dorsal hippocampus"，Results 也只提海马 NE 与"frontal‑subcortical circuit"。正文却另有整节报告 BLA 与 mPFC 注射（Figure 5），且结论是"这两个位点不产生类 PTSD 表型"。这是全文唯一能支撑"海马特异性"的阴性对照，摘要一字未提。摘要的取舍使读者只看到"海马注射有效"，看不到"其他位点无效"，而后者正是区域特异性主张的另一半。

### 结论里的 "first" 缺少限定语

CONCLUSIONS 写 "To our knowledge, our results are the first to show that microinjections of a low dose of propranolol in the dorsal hippocampus can induce PTSD‑like memory impairments in animal"。这句话里唯一能限定范围的是 "microinjections ... in the dorsal hippocampus"，但它同时被 "PTSD‑like memory impairments in animal" 这一宽泛宾语覆盖。同段紧接着承认 "propranolol may have an overall effect on memory consolidation in other behavioral tasks"，说明作者清楚表型并非 PTSD 特有；既然如此，"first to show ... PTSD‑like" 应改为"首次观察到海马内低剂量普萘洛尔可在该条件化范式中改变恐惧辨别"，把疾病名从断言位置撤下。

## 版本与同行评审状态

本文在所提供的元数据中没有 peer_reviewed 记录，无法据此确认同行评审状态。所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因而没有页码、没有期刊页眉页脚，也无从由版式判断它是出版方定稿还是接收稿。正文中没有交代期刊采用开放评审、单盲还是其他形式，也未提及预印本。全文未见勘误、更正或版本更新的说明；是否存在后续更正，本批判无法核实。文中 "Supporting information" 一节为空，补充图在本批判所据文本中缺失，这一点同样无法通过版本信息弥补。

DeepSeek
