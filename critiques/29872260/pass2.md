# 川崎病中的未成熟血小板与阿司匹林抗血小板治疗反应（*Drug Design, Development and Therapy*，2018）
证据基础：全文（*Drug Design, Development and Therapy*，2018；DOI: 10.2147/dddt.s163705，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标志物与结局在同一时刻测量，"预测"在时间上没有立足点

CAL 的判定方式是「Echocardiography was obtained within 2 weeks of the disease onset」，而血样是「before aspirin treatment」采集的——两者处在同一个急性期窗口内。也就是说，"高 11-DH-TXB2/sCD40L/sP-selectin/IPF"与"存在冠脉病变"是同时被观察到的两件事，不是先后发生的两件事。引言把本文的任务写成「investigated the prognostic factors for evaluating the degree of vasculitis and the effect of antiplatelet therapy」，摘要与结论把它写成「risk factor and experimental biomarker for CAL」。预测标志物的最低要求是"先测标志物、后看结局"，而本文的设计连这一条都不满足：它是一项横断面的同期比较，加一个治疗前后的自身对照。真正能支撑"预测"的设计是从治疗前标志物出发，随访 1 个月、2–3 个月的超声结局，看基线水平能否区分后来出现 CAL 与未出现者；本文没有这样的随访数据，却使用了预测的语言。

### 11-DH-TXB2 不是血小板特异的指标，作者自己写明了这一点

讨论中有一句关键的自陈：「The 11-DH-TXB2 levels also reflect the amount of TXA2 derived from other sources besides platelets, such as macrophages and monocytes」。这意味着血浆 11-DH-TXB2 升高既可能反映血小板活化，也可能反映血管壁与单核巨噬细胞的炎症性 TXA2 生成。在川崎病这种全身性血管炎中，后一种来源恰恰是不可忽略的——冠脉受累本身就是血管壁炎症的表现。于是"11-DH-TXB2 在 CAL 组更高"更简约的解释是"血管炎症更重的患者产生更多 TXA2"，而不是"血小板对阿司匹林反应更差"。要区分两者，需要血小板特异的读数（例如血清 TXB2 在体外凝血后测定、或血小板聚集试验、或尿 11-DH-TXB2 按肌酐校正），本文只有血浆一项。作者在承认这一混杂之后，仍然把 11-DH-TXB2 写成「a risk factor and experimental biomarker for CAL」，承认与结论之间没有过渡。

### 对照组只采一次血，因此"治疗后可下降"这一动态结论没有对照

23 例健康儿童「blood samples were collected only once」。川崎病组有治疗前与治疗后两个时点，对照组只有一个时点。于是所有"治疗后下降"的推断都是单组的自身前后比较，缺少一个同样经历 7–14 天时间间隔、同样接受采血与检测流程的对照来排除时间效应、批次效应与回归到均值。这在血小板指标上尤其要紧：IPF 在急性炎症期升高、随炎症消退而下降是已知的时间过程，而本文无法区分"阿司匹林降低了 IPF"与"炎症自行消退使 IPF 回落"。作者在讨论中写「high IPF is caused, at least in part, by Kawasaki disease, which reflects the high platelet turnover」——这句话实际上承认了 IPF 的变化可以由疾病本身解释，那么治疗前后 IPF 的下降也就不必然归因于阿司匹林。全文没有一例未用阿司匹林的川崎病对照（这在伦理上不易实现，但可以用治疗延迟期或历史对照作补充说明），也没有把 IPF 的变化与炎症指标（CRP、白细胞、ESR）的变化放在同一个模型里。

### "生物标志物"的判别能力一次也没有评估

将其称为 biomarker，至少需要给出判别性能：ROC 曲线、曲线下面积、在某个切点下的敏感度与特异度、以及相对于现有指标（CRP、白细胞计数、血小板计数、IVIG 反应性、日龄）的增量价值。本文给出的是组间均值比较与相关系数，没有任何一项判别分析。以 44 例、21 例 CAL 的规模，即使 AUC 达到 0.7，置信区间也会很宽，作者本应报告并讨论这一点。此外，四个候选标志物之间高度相关（IL-1 与血小板活化通路共享上游），Table 2 把它们同时放进一个模型，却没有报告共线性诊断（方差膨胀因子或相关矩阵），而 Table 2 的 R 值（sCD40L 0.556、sP-selectin 0.535）已提示它们彼此之间可能存在较强相关。在这种情形下，"哪一个指标独立"这一问题的答案对模型设定极为敏感。

### 讨论用尿液检测的文献来支撑血浆检测的结果

讨论在交代 11-DH-TXB2 的方法学背景时写「Chaudhary et al. found that statin with high-dose aspirin therapy was associated with a reduction in urinary 11-DH-TXB2 levels in diabetic patients」，随后又引用「urinary 11-DH-TXB2 levels may be a marker to determine the anti-inflammatory effect」。而本文测的是血浆。尿液与血浆的 11-DH-TXB2 在采样窗口、肾脏排泄、肌酐校正与正常值范围上都不同，把尿液研究的结果拿来为血浆测量提供外部效度，需要一句说明二者可比的依据，本文没有。同一段还引用「Santilli et al demonstrated a dose-dependent effect of aspirin on the 11-DH-TXB2 levels in patients with stable coronary artery disease」——那是成人的稳定冠心病，与儿童急性血管炎在剂量（本文 30–50 mg/kg/day 后转 3–5 mg/kg/day）与病理背景上都不可直接类比。

### 单中心、无随访、无事件终点

本文的结局变量是"超声所见的冠脉内径"，不是冠状动脉事件（血栓、心肌梗死、巨大动脉瘤、死亡）。对川崎病而言，最有临床意义的结局是随访 1–3 个月后的冠脉转归与是否出现巨大动脉瘤，本文既没有随访，也没有事件。作者在局限性中只写了一条「the sample size in the current study is still not large enough」，没有提及 IVIG 无应答者的排除、标志物与结局同期测量、对照组仅单次采血、以及缺少判别分析这四项更为根本的限制。一句"样本量不够"无法覆盖设计层面的问题：即使把样本量扩到十倍，横断面设计仍然不能回答"能否预测"。

### 无法核实（需补充材料）

治疗后 1 个月与 2–3 个月的冠脉超声随访；冠状动脉事件的发生率；ROC/AUC 与最佳切点；四个标志物之间的相关矩阵与共线性诊断；炎症指标（CRP、ESR、白细胞）的同期变化；对照组是否可做第二次采血以排除时间效应；血浆与尿液 11-DH-TXB2 的可比性说明；阿司匹林剂量调整与依从性记录。以上正文与表格均未提供，本批判无法核实。

DeepSeek
