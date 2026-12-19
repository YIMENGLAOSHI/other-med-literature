# 以腺相关病毒递送工程化 tRNA–酶对至无义突变小鼠模型（*STAR Protocols*，2022）
证据基础：全文（*STAR Protocols*，2022；DOI: 10.1016/j.xpro.2022.101950）

## 第一遍：作为"方法学证据"的设计审查

### 这是协议，不是结果论文，评的应是可执行性

全文结构为 Summary、Before you begin、Key resources table、Step-by-step method details、Expected outcomes、Limitations、Troubleshooting，属典型 STAR Protocols 模板。它不承担"证明疗效"的任务，因此不该拿 RCT 的术语去套。但它确实在 Expected outcomes 里给出了具体数值型预期（4、6、8 周握力上升，4–8 周 dystrophin 蓄积），这些预期来自何处、由谁产生，决定了读者能把它当"经验"还是当"二手结论"。

### 预期结果的原产地写在图注里

Summary 与 Before you begin 都写明"For complete details on the use and execution of this protocol, please refer to Shi et al. (2021)"；Fig. 5A–B 的图注与 Fig. 9E–F 的图注分别标注 "(Shi et al.)"，其中 Fig. 9 的图注还写 "Data are mean ± s.d. (Shi et al.) (expected outcomes)"。也就是说，protocol 展示的关键图像与统计量并非本研究报告的新实验，而是 2021 年原始论文的复现图。这在协议类文章里可以接受，但必须让读者一眼分辨"哪张图是本协议作者新做的"、"哪张图是转引的"。本文把两者混在同一编号序列里，只靠括号里的作者名区分，读者极易把 Fig. 9 的握力差异当成协议自带的验证数据。

### 分组表少了一个必要的臂

Step-by-step 的 "Experimental mice groups" 表列出四组：mdx + AAVPyl + NAEK（处理组）、mdx + AAVPyl + 生理盐水（处理阴性）、mdx + AAVctrl（病毒对照）、C57BL/6 野生型（mock），每组 n = 3–5。缺的是"mdx + 不含 AAV + NAEK"这一臂。缺了它，就无法判断非天然氨基酸本身的长期给药是否改变了 mdx 的肌力或行为——NAEK 是外源小分子，其体内代谢与蓄积在 mdx 这种慢性肌病背景下并非无关变量。同理，也没有"野生型 + AAVPyl + NAEK"这一臂来观察通读在正常肌肉中的背景活性。

### 病毒剂量与给药量的单位是空的

全文反复出现 "high titers""concentrated AAV"，滴定流程（qPCR 标准曲线、WPRE/ITR 引物、DNase I 处理）写得很细，但没有任何一处给出实际给药剂量：没有 vg/只、没有 vg/kg、没有注射体积与病毒滴度数值。这是 AAV 体内实验最不可省略的参数，缺它，读者只能"做到高滴度再打"，无法复现暴露量。

NAEK 的剂量同样含糊：配制段写"259 mg NAEK 溶于 10 mL 去离子水，终浓度 100 mM"；给药段又写"浓度可在 250 与 1 000 mg/mL 之间调整，注射体积 50–200 μL（50 mg NAEK）"，分组表则写"50 mg per two days"。三个描述无法折算到同一个量：按 100 mM 的母液计，50 mg 对应的体积远超 200 μL 上限；而 "50 mg" 也没有说明是每只鼠还是每公斤体重。以 25 g 小鼠估算，50 mg/只相当于 2 g/kg 量级，若原意是 mg/kg，则实际剂量相差两个数量级。

### 统计与样本量的处理方式

本文没有 "Quantification and statistical analysis" 一节（该刊模板通常要求），仅在 Fig. 9 图注给"Data are mean ± s.d."。区间写法 n = 3–5 未说明为何浮动；握力测量"每只测 4–6 次取均值"，这是技术重复，不能替代生物学重复的只数。文中确实有一句值得肯定的话：握力测试"we design a double-blind study ... to measure the outcomes after treatment with no bias"，说明作者意识到评估偏倚；但同一段里的"randomly picked"只涉及挑选测试个体，没有交代分组随机化的方法。

DeepSeek
