# 广州女性（而非男性）饮茶与冠心病风险降低相关（*Nutrition Research and Practice*，2019）
证据基础：全文（*Nutrition Research and Practice*，2019；DOI: 10.4162/nrp.2019.13.5.393，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 标题级结论缺一个交互检验

全文的核心是"女性有效、男性无效"。文中的做法是按性别分层，各跑一套 logistic 回归，女性组得到 "adjusted OR = 0.484, 95% CI: 0.242–0.968, P = 0.0403"，男性组得到 "adjusted OR = 1.672, 95% CI: 0.909–3.074, P = 0.0982"，于是得出性别差异的结论。这在统计上是不成立的：一个显著、一个不显著，并不等于两者之间存在差异。要主张"性别修饰了饮茶与 CHD 的关联"，必须在含全部样本的模型里加入"性别 × 饮茶"的交互项，并报告交互项的 P 值与似然比检验。全文没有这个检验，标题与摘要却把它写成了确定性结论。以本文的数字为例，女性 OR 的 95% 置信区间是 0.242–0.968，男性是 0.909–3.074，两个区间在 0.909–0.968 这一段重叠，点估计的比值比约为 3.5，但重叠的置信区间意味着"两者不同"这一判断的不确定性相当大。

### 数十次亚组比较没有校正，头号结果刚好跨过 0.05

研究把饮茶拆成五个维度：是否饮茶、茶的类型（不饮/半发酵/全发酵）、每次量（不饮/1–2 杯/>3 杯）、每周频率（不饮/1–3 天/4–5 天/>6 天）、年限（不饮/0–10 年/10–20 年/>20 年），每个维度又按性别分层，总计报告了二十余个 OR。统计一节只写 "A P < 0.05 indicated a significant difference"，没有任何多重比较校正。在这种比较规模下，按 α=0.05 计，即使全部为真零假设，期望也会出现约一个"显著"结果；而全文的头号结果恰好是 P = 0.0403——刚刚跨过阈值。更强的几个结果（半发酵茶 OR = 0.210、P = 0.0008；每周 >6 天 OR = 0.183、P = 0.0112）都是亚组内的亚组，样本进一步被切小，其置信区间宽度（0.084–0.522、0.049–0.679）说明每一格里的病例数并不多。

### 剂量—反应不单调，这更像噪声的指纹

若饮茶确实保护，通常应看到随量、随时长递增的趋势。本文的实际形态是：每次 1–2 杯有效（OR = 0.291），>3 杯无效；每周 4–5 天无效，>6 天有效；年限 0–10 年无效，10–20 年有效（OR = 0.360），>20 年又无效。三个维度都是"中间一格有效、两端无效"的倒 U 形。作者用"关键时间窗"（"a 'critical time window' for the prevention of CHD in women"）来解释年限的非单调，但同一个解释无法同时覆盖量与频率的倒 U 形，而文中也没有给出任何支持"窗口"的独立证据（如茶多酚暴露的生物标志物）。在流行病学中，非单调且集中在中间亚组的结果，最常见的解释是抽样波动与亚组切分，而不是生物学窗口。作者没有做趋势检验（trend test），也没有把分类变量当作连续变量看线性趋势，这是判断剂量—反应的标准做法。

### 对照是"同期住院的非 CHD 患者"，但没说是些什么病

`SUBJECTS AND METHODS` 写 "Non-CHD patients who had been hospitalized during the same period were recruited, and their exclusion criteria were similar to those for the CHD patient group"。医院对照是病例对照研究里偏倚最大的环节之一：如果对照以消化系统、呼吸系统疾病为主，其饮食与生活方式可能与冠心病患者系统性不同；如果对照里含有因饮茶相关疾病（如失眠、胃病）就诊者，还会引入选择偏倚。文中没有给出对照组的疾病构成，Table 1 也没有列。此外，病例与对照在年龄、BMI、高血压、高脂血症、糖尿病史上都不平衡（"the two groups' age distributions were different ... more CHD patients had histories of hypertension, hyperlipidemia, and diabetes"），这些通过回归调整可以部分处理，但调整模型的协变量多达十个（"BMI, age, blood pressure, history of hypertension, history of hyperlipidemia, history of diabetes, smoking, exercise, naps, and wine consumption"），在按性别分层后每格的事件数是否支撑这么多参数，文中没有报告女性与男性各自的病例数。

### 生物标志物没有方法学，且它们是结局而非混杂

摘要写 "Blood samples from all cases were examined"，结果报告了 LVEF、LDH、CKMB、HDL、FBG、APTT 六项，并在 Table 2 中显示病例组更差。但全文没有一段方法描述这些指标是怎么测的：什么仪器、什么试剂、是否空腹采血、采血距入院多久、LVEF 是超声还是造影测得。更根本的问题是逻辑位置：这些指标是在 CHD 确诊后测的，反映的是疾病严重程度，而不是饮茶与 CHD 之间的中介或混杂。作者在讨论中把它们当作机制证据（"tea polyphenols promote cardiac function and energy metabolism in ex vivo rat heart"、"tea consumption could decrease triglyceride and cholesterol levels"），等于用结局去解释暴露与结局的关联，方向反了。若要用生物标志物支持机制，应当比较饮茶者与非饮茶者之间的 HDL、FBG 等水平，而不是比较病例与对照。

### 饮茶问卷的时间框架自相矛盾

`Tea consumption assessment` 写 "Beverage consumption was assessed by asking: 'Did you regularly consume tea, including black tea, oolong tea, or green tea, during the last year?'"，即暴露窗口是"去年一年"。但同一份问卷又问年限，分类为 "none, 0–10 years, 10–20 years, or > 20 years"。一个是"过去一年"，一个是"累计年限"，两者的参照期不同，而结果分析把两类变量并列使用。对病例而言，"过去一年"很可能包含了发病、住院与确诊的阶段，患者可能因病改变饮茶习惯（例如因心悸、失眠而减少浓茶），这种反向因果在病例对照设计中无法排除。文中没有问"确诊前后饮茶是否改变"，也没有把暴露窗口前移到发病之前。

### 无法核实（需补充材料）

女性与男性各自的病例数、对照数；对照组的疾病构成；饮茶者与非饮茶者的基线特征（Table 1 是否按饮茶分层）；生物标志物的检测方法、仪器、空腹状态与采血时点；LVEF 的测量方式；吸烟、运动、午睡、饮酒的具体定义与量化；"1–2 cups/time" 与 "cups/day" 两种口径在分析中如何统一（结果段一处写 "1–2 cups of tea per day"，方法段写 "1–2 cups/time"）；茶浓度与冲泡方式；是否校正总液体摄入、咖啡、教育程度与收入；交互检验；趋势检验；多重比较校正。

DeepSeek
