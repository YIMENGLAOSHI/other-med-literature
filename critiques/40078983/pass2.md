# ICA-qPCR 与 PMA-qPCR 用于完整感染性 H1N1 病毒的快速定量（*Biosafety and Health*，2024）
证据基础：全文（*Biosafety and Health*，2024；DOI: 10.1016/j.bsheal.2024.11.004，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 与 CCID50 的相关性不能作为「测的是感染性」的证明，因为两者的误差同源

全文的证据骨架只有一条：新方法的读数与 CCID50 滴度高度相关，所以新方法能代表感染性。这条推理在结构上是循环的。CCID50 与 ICA-qPCR 用的是同一份病毒悬液的同一组稀释，稀释倍数本身就是两者共同的自变量；在十倍稀释系列里，任何一个随浓度单调变化的读数都会与滴度呈现极高相关，哪怕它测的是总蛋白、总 RNA 或者浊度。r > 0.99 在这类设计里几乎是必然结果，它证明的是「稀释做对了」，不是「读数等于感染性」。

更关键的是参照标准本身的误差从未被处理。CCID50 用 Reed-Muench 法计算，其 95 % 置信区间在常规 4 孔或 8 孔稀释下通常跨越半个数量级以上；本文既没有给出 CCID50 的重复测定结果，也没有给出任何一次滴定的置信区间，却把新方法与之的偏差精确到小数点后三位（y = 1.047x − 1.471）。当参照标准自身的不确定度大于待评方法声称的分辨率时，这种精确是一种假精确。若要证明新方法测的是「感染性」，需要的是与感染性唯一相关的独立证据——比如中和抗体阻断、融合抑制剂处理、或热灭活梯度下的同步衰减曲线——而不是又一条与稀释倍数共线的回归。

### 灭活后仍能检出信号，作者把它读成了成功，方向恰好相反

「ICA-qPCR and PMA-qPCR are both useful for identifying intact H1N1 virus in inactivation experiments」一节写道：「following the confirmation of the H1N1 virus's noninfectious status through CCID50 assays, an average of log10 1.37 GCs were detected in heat inactivation experiments, and log10 1.16 GCs were detected in UV-irradiation inactivation experiments using ICA-qPCR methods. The results obtained using PMA-qPCR were significantly greater than those obtained using ICA-qPCR. Thus, the developed ICA-qPCR and PMA-qPCR methods were able to detect the presence of intact infectious H1N1 viruses following the completion of the inactivation treatments.」

这段推理把因果读反了。CCID50 已经确认样本不再有感染性，此时任何阳性信号都是假阳性，是方法失效的度量，而不是方法灵敏的证明。作者用「were able to detect」把这一失败表述成能力，一个「Thus」把反证转成了正证。同一节末尾又写「ICA-qPCR demonstrated greater reliability in measuring intact infectious H1N1 viruses under conditions of incomplete inactivation」，理由是 PMA 的读数更高——在灭活样本里读数更高意味着更多的非感染性颗粒被误判为完整，这是更差的特异度，不是更差的「可靠性」问题。

这一节还暴露出一个未被承认的原理性缺陷。UV 254 nm 主要损伤核酸，对囊膜蛋白与膜完整性的破坏很小；PMA 只能穿过破损的膜，因此对 UV 灭活的病毒几乎必然失效。文中确实观察到「PMA-qPCR were significantly greater than ... ICA-qPCR」，这正是原理预测的结果，作者却没有把它写成方法的适用边界，只用「the less severe destruction of the envelope may explain」带过，并把结论收束为两种方法都可用于灭活验证。对于以「inactivation validation」为核心应用场景的论文，这一条足以限定其适用范围：对 UV 灭活，PMA-qPCR 不应被推荐。

### 「环境监测」的验证是实验室加标回收，不是真实基质

「ICA-qPCR and PMA-qPCR are suitable for identifying intact infectious pathogens in wastewater and biological materials」一节的原文是：「In a laboratory setting, pathogen-contaminated water was enriched, and both the ICA-qPCR and PMA-qPCR methods were able to successfully detect intact infectious H1N1 viruses in wastewater samples that had been recycled.」这里的关键限定词是「In a laboratory setting」与「pathogen-contaminated」：水是人为污染的，富集是用镁铝吸附沉淀做的，所谓「recycled」指的是经过这套自建流程回收的样本。

用自加标、自回收、自检测的闭环去支持「可用于污水监测」，缺的正是环境样本最难的那一环——基质抑制与回收率。真实污水含腐殖酸、金属离子、洗涤剂与高背景微生物，对 RT-qPCR 的抑制可使 Ct 值偏移两到三个循环，对 PMA 的光活化效率也有影响；而这些在自加标体系里都被稀释掉了。文中没有给出任何一份真实污水样本的回收率、抑制对照（如内标或基质加标）、或与原位浓度水平的比对。Fig. 6A 展示的 GCs 也只能说明「加进去的病毒能被读出来」，不能说明「污水里的病毒能被定量」。

### 从一株实验室适应株推到「其他高致病性病原」，中间没有任何数据

摘要与结论反复出现的表述是「These methodologies can also be utilized to detect other highly pathogenic pathogens」「can be further applied to wastewater or pathogen-related physical surfaces in high-level biosafety laboratories」。支撑这一外推的实验只有两类：一是禽源 H1 亚型（A/Wild bird/Heilongjiang/x35YG/2020 等四株）与 H1N2、H1N8、H1N9 被检出；二是 H3N2、H5N1、H7N9、IBV、HPIV1 与麻疹病毒在特异性试验中未被扩增。

第二类恰恰是反向证据。H5N1 与 H7N9 是文中点名的高致病性病原，它们出现在 Fig. 1D 的熔解曲线里是为了证明「不交叉」，即这两类病毒在本方法下读数为阴性。用「检测不到 H5N1」的实验去支持「可用于检测 H5N1」，逻辑上不成立。第一类则只覆盖 H1 亚型内部，且都是鸡胚尿囊液里的高滴度实验室毒株，与「highly pathogenic pathogens」所指的 H5/H7 分支相差一个亚型。真正需要验证的是：换一个亚型，HA 保守区是否仍然保守、吸收用细胞是否仍然敏感、PMA 穿透效率是否仍然可比。这三项一项都没做。

### 两种方法彼此不一致，却被并列推荐为培养法的替代

「ICA-qPCR and PMA-qPCR show moderate correlations in the quantification of intact infectious viruses」一节的措辞是「moderate correlation」「weak agreement」：R² = 0.7837，Sy.x = 0.6163，ΔGC 均值 1.534、中位数 1.683，「slight variation of 39.86 %」，Bland-Altman 图上多数点落在 95 % 一致性界限之外。作者自己的判断是「Although the ICA-qPCR and PMA-qPCR assays exhibited weak agreement in the Bland-Altman analysis」——但紧接着用「they both demonstrated a satisfactory linear relationship with the infectious titers」把它化解掉，最终结论仍是两者都可用于快速定量。

这是把「相关」与「一致」混为一谈的典型。Bland-Altman 存在的意义就是回答「两种方法能不能互换」，本文给出的答案是明确的不能：同一份样本，两种方法报告的 GCs 可以相差一个数量级以上，ΔGC 的离散度接近 40 %。在这种一致性水平下，把两者并列为「alternatives to traditional methods」会让使用者误以为可以任选其一，而实际上选哪一个会改变结论。合理的写法应当是：两者各自与滴度相关，但在同一滴度下读数不可互换，需按场景（有敏感细胞用 ICA、无细胞用 PMA）分别建立各自的换算曲线。

### 「完整」与「感染性」被当作同义词，而膜完整性只是必要条件

全文的概念基石是「intact infectious virus」，两个词被连写，仿佛「完整」即「有感染性」。PMA 的化学原理决定了它只能回答一个问题：膜是否破损。膜完整但基因组已受损（UV、部分化学灭活）、膜完整但 HA 已失活（抗体中和、低 pH 预处理）、膜完整但未能释放基因组的颗粒，在 PMA-qPCR 里全部读作阳性。ICA-qPCR 稍好一些，因为它至少要求颗粒能附着到敏感细胞上，但如前所述，附着不等于进入。

因此本文能支持的结论上限是：「ICA-qPCR 可定量能附着于 MDCK 的病毒颗粒，PMA-qPCR 可定量膜完整的病毒颗粒」。二者都小于「感染性」。作者在讨论里其实写出了这一层：「Further investigation is necessary to determine whether the PMA-qPCR method can accurately indicate true viral infectivity」，但摘要与结论没有继承这个限定，反而写成「The number of genome copies quantified by the ICA-qPCR and PMA-qPCR methods was strongly correlated with the infectious titer ... thereby enabling the estimation of virus infectivity」。摘要的读者不会读到讨论里的那句自我限定。

### 样本基质与滴度区间都不代表目标场景

支撑方法性能的全部样本可以归为三类：MDCK 培养上清（PR8 实验室适应株）、鸡胚尿囊液（禽源 H1 与 H1N2/H1N8/H1N9）、实验室加标并吸附浓缩的水。前两类的共同点是滴度高、基质干净、病毒以游离颗粒为主；目标场景（污水、物体表面、高等级实验室的表面拭子）的共同点是滴度低、基质脏、病毒可能已成团或被蛋白包裹。

这一错配在数据上留下了直接证据：Table 1 显示 PMA-qPCR 在 2.0 与 2.7 log10 CCID50/mL 处没有可报告值，ICA-qPCR 在 2.0 处的 RSD 为 53.68 %。也就是说，方法在低滴度端恰恰是最不稳定的，而低滴度端正是环境监测的常态区间。把这个区间的问题留给读者自行从表格里发现，而在正文与摘要中只强调「2.5 小时」「3 小时」的速度优势，构成了选择性呈现：速度是这个方法真正的长处，灵敏度与低端稳定性则是它真正的短板，后者被表格承担、被叙述淡化。

### 无法核实（需补充材料）

CCID50 参照值的重复测定与置信区间；用于证明「读数等于感染性」的中和或融合抑制对照实验；真实污水（非实验室加标）样本的回收率与 PCR 抑制对照；UV 灭活梯度下 PMA-qPCR 与 CCID50 的同步衰减曲线；H5N1、H7N9 在 ICA-qPCR 与 PMA-qPCR 下的实际读数；禽源 H1 样本的滴度范围与基质类型；ΔGC 39.86 % 的计算口径（是变异系数还是相对偏差）；Bland-Altman 图中落在一致性界限外的点数；30 份比较样本是否为同一毒株的稀释系列。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
