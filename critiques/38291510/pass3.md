# 琥珀酸–SUCNR1 的致病作用：经 M2 巨噬细胞诱导肾间质纤维化的关键功能（*Cell Communication and Signaling*，2024）
证据基础：**非全文批判（仅摘要+元数据）**（DOI: 10.1186/s12964-024-01481-5）

## 第三遍：写作、报告规范与可复现性

### 标题把只在一端被操纵的两个分子绑成一个通路名

标题为 "The pathogenic role of succinate-SUCNR1: a critical function that induces renal fibrosis via M2 macrophage"。"succinate-SUCNR1" 这一连写形式暗示配体—受体轴整体被验证，而实际上体内只操纵了配体一侧（饮水负荷），受体一侧仅在培养细胞中被沉默。"pathogenic role" 与 "a critical function" 两个断言叠加，"via M2 macrophage" 又指定了中介。三个断言各自都比摘要能交付的证据强一档。标题还有一个语法问题：冒号后的 "a critical function that induces..." 与前段没有形成同位关系，读者不知道这个 function 指的是受体的功能还是琥珀酸的功能。

### 信号通路缺磷酸化位点，而位点决定推论方向

摘要写 "p-Akt/p-GSK3β/β-catenin"，既未注明 Akt 的磷酸化位点（Ser473 或 Thr308），也未注明 GSK3β 是 Ser9（抑制性）还是 Tyr216（激活性）。两个位点的磷酸化方向相反、对下游的后果也相反：纤维化语境中通常指 Ser9 磷酸化导致 GSK3β 失活、β-catenin 得以稳定，但摘要没有写，读者只能自行补全。β-catenin 只以总蛋白形式出现，未说明是否检测核转位或非磷酸化的活性形式，而后者才是"β-catenin 信号被激活"的直接读数。

### 缩写与命名的规范问题集中在方法与标题

"SUCNR1" 在标题第一次出现，摘要正文没有给出全称（succinate receptor 1）；该受体的旧名 GPR91 也未出现，按旧名检索的读者会漏掉本文。动物品系写作 "C57/BL6"，规范写法为 C57BL/6。"anti-CTGF(connective tissue growth factor) antibody" 把缩写定义塞进括号且紧贴词尾，中英文排版都难读。这些都是编辑层面的问题，但信号通路论文的读者正是靠这些细节判断实验做到了哪一步：位点、抗体、品系写法，三者都是可复现性的零件。

### 结果段是一串动词，没有量

"Succinate caused renal interstitial macrophage infiltration, activation of profibrotic M2 phenotype, upregulation of profibrotic factors, and interstitial fibrosis"——四个并列宾语全部没有名称与幅度：哪些促纤维化因子、升高多少倍、纤维化面积占比多少、每组几只。随后 "markedly depleted""prevented the increase" 同样无量。摘要不必是数据表，但一篇以"致病作用"为题的论文，至少应给出一个可比较的效应量（例如纤维化面积下降的百分比），否则"markedly"只是修辞。

### 方法句与结果句的施动者不一致

Methods 以被动语态罗列手段（"were administered""was confirmed""we employed"），Results 则全部转为 "Succinate caused" 这样的主动归因句，把试剂当作施动者。这种写法在摘要中常见，代价是抹掉了"外源给予的琥珀酸"与"内源性升高的琥珀酸"之间的区别，而后者才是 Background 段所引人群观察的对象。同一摘要里两种视角并存而无一字过渡，读者容易把饮水负荷实验读成对内源代谢的模拟。

### 模型与终点的选择理由一句都没有

为什么是 12 周、4%、雄性、C57BL/6，摘要没有给出依据；为什么用外源琥珀酸负荷而不是糖尿病或肥胖模型（Background 正是从这两类人群切入），也没有解释。终点侧只写 "renal interstitial fibrosis"，未说定量方法（Masson、天狼星红、羟脯氨酸）与肾功能指标（肌酐、尿素氮、尿白蛋白）。在 CKD 语境下不报肾功能，是摘要层面最明显的一处缺口：纤维化面积可以上升而肾功能不变，二者在临床意义上并不等价。

### 数据、材料与伦理披露

摘要给出动物种系、性别与给药时长，但未给动物数量、伦理批号与所遵循的报告规范（如 ARRIVE）；未给细胞系来源、代数与鉴定（RAW 264.7 为小鼠、NRK-49F 为大鼠，跨物种使用需说明）；未给 siRNA 序列来源、抗体货号与稀释度；未给数据可得性声明。氯膦酸盐脂质体的剂量、给药途径与清除效率验证也不在摘要中，而清除效率恰恰是该实验成立的前提。这些内容用两三句话即可补齐，不补则第三方无法判断"巨噬细胞必要性"这一步是否真的做到。

### 无法核实（需补充材料）

- 动物伦理批号、动物数量与随机化／盲法安排；
- 琥珀酸的盐型、给药浓度换算与饮水量记录；
- 纤维化定量方法与肾功能指标；
- siRNA 序列、转染条件与敲低效率；
- 抗体货号、稀释度与种属匹配；
- 细胞系来源、代数与支原体／STR 鉴定；
- 统计方法与每组独立实验次数；
- 数据可得性与补充材料；
- 是否存在共培养或条件培养基实验。

## 版本与同行评审状态

文本头给出 PMID 38291510，PUBLICATION TYPES 为 "Journal Article; Research Support, Non-U.S. Gov't"，说明这是 MEDLINE 收录的期刊论文，且有非美国政府资助；期刊 *Cell Communication and Signaling* 为开放获取刊。本库未记录该刊对本文采用的同行评审类型（单盲、双盲或开放评审）、审稿报告是否随文公开、以及版本差异（预印本、AOP 或正式版）。摘要不含收稿与接收日期，无法确认其为最终版而非接收稿。因此本文在写作与报告层面的判断只能按"已发表版本"对待。

DeepSeek
