# 尿素转运蛋白的尿素渗透机制与三类抑制模式的结构解析（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-54305-y）

## 第二遍：证据强度与结论边界

### 静态快照被用来叙述运动过程

Discussion 给出四步渗透模型：尿素先由 Q231^Pb 氢键捕获，经 T3385^b 侧链摆动进入 Sm 区，在 Sm 区与 T3385^b、T1765^a 交替成键使羰基氧重定向，最后由 Q67^Pa 摆动送入胞内；并进一步断言通道两侧疏水残基对"只允许一个尿素分子占据某一位置"，因而"每次只朝一个方向转运"。原文用 "we finally speculated" 引出，措辞本身是克制的；但摘要与 Fig. 1j 的示意图把同一流程画成既成机制。支撑材料只有两类：2.6–3.3 Å 的静态密度，以及不含水的 metadynamics 自由能面。没有正向/反向通量对照实验，没有单通道记录，没有停流动力学，因此"氢键接力驱动"与"浓度梯度下的狭缝扩散"两种解释无法被区分。

### 落点在 UT-A1，实验对象却是 UT-A2

Fig. 1c 明确记录 hUT-A1 在昆虫细胞膜上 "no detectable expression"，全文因而不存在任何 UT-A1 的结构或功能数据。摘要的落点却是 "selective human UT-A inhibitors as a new class of salt-sparing diuretics"——体内承担尿素重吸收、受血管加压素调控的是内髓集合管上的 UT-A1 与 UT-A3。作者用 "hUT-A2 是 hUT-A1 的 C 端一半"搭桥，这是序列层面的类推；UT-A1 多出的 N 端是否改变 L-P 口袋、UCBP、SCG 三个位点的构象与可及性，本文无法回答。

### "选择性"的方向被写得比数据好看

ATB3 的原始表述是 IC₅₀ 6.38 ± 0.54 μM 针对 hUT-A2，"showing approximately 6-fold stronger inhibition potency toward UT-B"——即对 UT-B 更强、对 A2 更弱。Discussion 却把它列为经 L-P 口袋实现选择性的范例，读者极易读成"对 A2 选择性更好"。CF11 的 "EC₅₀ approximately 10 times better for UT-A1 than UT-B" 与 HQA2 的 "IC₅₀ for UT-A1 vs. UT-B is approximately 5 μM vs. 50 μM" 都注明引自 Supplementary Table 4，即既有化合物文献而非本研究测定。真正在本研究内测过两侧的是 25a 的突变体分析，而那部分只有 A2 侧 IC₅₀ 比值，没有 UT-B 侧的平行测定。

### 过表达体系与髓质生理浓度相差两个数量级

功能实验在瞬转 HEK293 中进行，底物为 50 μmol/L 或 10 mmol/L 尿素、孵育 30 min。肾内髓的尿素浓度在数百 mmol/L 量级，且 UT-A2 在体内与 UT-B、水通道及尿素循环酶共存于同一膜域。25a、ATB3 的"竞争性"性质是在低底物条件下定义的；在数百 mmol/L 尿素背景下竞争性抑制的可克服程度，以及 CF11"允许进入、阻止通过"的 uncompetitive 描述是否仍成立，均未检验。这是抑制模式分类能否外推到生理条件的关键缺口。

### 三个未做的关键对照

其一，缺脂环境对照：全部结构在 LMNG/CHS 胶束中取得，且经戊二醛柱上交联，交联可能选择性稳定某些构象，没有 nanodisc 或脂质体数据可比。其二，缺同一流程下的 apo/配体配对精修：要主张配体诱导的构象变化，最低要求是同一套数据处理与精修参数下的差异分析。其三，缺 UT-A1 构建体或 A2/A3 嵌合体的功能验证：L-P、UCBP、SCG 的选择性主张目前只建立在 A2 定点突变上。

### 与既有文献是"自洽"而非"独立重复"

三聚体形式与 dv_UT、牛 UT-B 的先例一致，渗透自由能面与 Han 等的 MD 结果一致，这些被引为旁证。但结构、模拟与功能实验出自同一批样品、同一套参数，属方法内自洽；同一体系内的一致性不能替代独立重复。摘要 "direct snapshots for the observation of urea transport" 的说法强于证据：密度图显示的是尿素在若干位点的占据，不是转运事件本身。

DeepSeek
