# miR-181a-5p 与 miR-181a-3p 协同抑制血管炎症与动脉粥样硬化（*Cell Death & Disease*，2019）
证据基础：全文（*Cell Death & Disease*，2019；DOI: 10.1038/s41419-019-1599-9）

## 第二遍：证据强度与结论边界

### 题目承诺的"协同"在动物身上从未出现过

题名写 "cooperatively restrict vascular inflammation and atherosclerosis"，摘要写 "MiR-181a-5p and miR-181a-3p cooperatively receded endothelium inflammation compared with single miRNA strand"。体内部分（Figure 2、3、7）始终是三个平行组：对照、5p 单给、3p 单给，没有一组同时接受两条 miRNA。也就是说，"协同"只在 HUVEC 的共转染实验（Figure 8）中被观察过，而动脉粥样硬化这一终点上根本没有联合给药的数据。把一个体外细胞实验的观察写进题名并覆盖"atherosclerosis"这个体内终点，是本文结论边界上最大的一处越界。

### 3 倍过表达换来六成斑块减少，剂量维度是空的

主动脉内膜的 miR-181a-5p 仅升高 3.1 倍、miR-181a-3p 升高 2.3 倍（Figure 2b、2c），对应的终点却是主动脉油红 O 面积从 49.8 ± 3.6% 降到 19.1 ± 0.7%、主动脉窦斑块从 0.53 ± 0.04 mm² 降到 0.24 ± 0.02 mm²（Figure 2d、2f）。一个内源丰度本就较高的 miRNA 提高三倍即带来过半的斑块缩减，这在 apoE−/− 模型里属于很大的效应量；而全文只有一个剂量点，没有低剂量组，也没有检测斑块内 miR-181a 的绝对拷贝数。缺少剂量-反应，读者无法判断这是真实的因果剂量效应，还是高剂量核酸制剂带来的非特异效应（如 TLR 激活、肝摄取后的全身炎症改变）。与之配套的血清总胆固醇、甘油三酯、LDL 与 HDL 数据只出现在 Table S1 与 S2，正文没有给出任何一个数值。

### miR-181a-5p 压低 NEMO 蛋白却不作用于其 3′UTR，这处反证没有被消化

Results 有一段非常直接的自我报告："MiR-181a-5p mimics or inhibitors also decreases or increases NEMO protein expression, but NEMO is not the direct target of miR-181a-5p because its mimics or inhibitor had no effect on NEMO 3′-UTR luciferase activity (Supplementary Fig. S7)"。作者的处理是把 NEMO 从 5p 的靶点名单里划掉，改以 TAB2 为直接靶点。但这一观察本身仍需要一个解释：一条 miRNA 改变了某蛋白的丰度而不作用于其 3′UTR，通常意味着间接调控（例如通过其他转录因子）或脱靶效应。若为间接，那么 Figure 6 中 5p 抑制 IKKβ/IκBα 磷酸化的部分就多了一条未经检验的通路；若为脱靶，则需评估 5p 高剂量下的其他表型是否也受影响。文中既未讨论，也未做 5p 的靶点谱测序。

### 回补实验的分量取决于载体是否带 3′UTR

证明"经 TAB2/NEMO 发挥作用"的关键一步是 "infection of adenovirus vector harboring TAB2 gene (Ad-TAB2) reversed 181a-5p mimics induced downregulation" 与对应的 Ad-NEMO 实验（Figure 7d、7i）。这类回补要成立，前提是外源表达的 TAB2/NEMO 缺少 miRNA 结合位点，从而不受 mimics 抑制；若腺病毒载体携带的是含 3′UTR 的全长转录本，那么"回补"只是把被压低的蛋白量补回来，不能证明 miRNA 的作用经该靶点中介。方法一节只写 "The adenovirus vector harboring TAB2 gene (Ad-TAB2) or NEMO gene (Ad-NEMO) was purchased from Vigene Biosciences"，没有说明插入片段是否包含 3′UTR，也没有给出感染复数与表达量验证。这一细节决定了 Figure 7d、7i 是"靶点中介"的证据还是"剂量对抗"的证据。

### 机制证据全部来自一种细胞与一种刺激

主力实验在 HUVEC 中完成，刺激以 TNF-α 10 ng/ml 为主（Figure 4–8）。oxLDL 与 LPS 的处理只放在 Supplementary Fig. S3 的 VCAM-1/ICAM-1 蛋白水平，没有重复 NF-κB 通路的时程。体内病变中 CD68⁺ 巨噬细胞减少 62% 与 54%、Ly6G⁺ 中性粒细胞减少 49% 与 46%、CD3⁺ T 细胞减少 61% 与 48%（Figure 3a–c），作者把这三项归因于内皮黏附分子下降。这个解释在逻辑上成立，但缺少一步直接验证：没有做体内单核细胞募集或过继转移实验，也没有测血浆趋化因子与可溶性黏附分子的水平。更值得注意的是，miR-181a-5p 在 T 细胞中已知增强抗原敏感性，本文在小鼠斑块里看到 T 细胞减少，与既有文献方向相反，讨论只用一句"our results here showed that T cell ... contents ... were virtually reduced"带过，没有解释这种组织层面的差异是否来自内皮靶点的主导。

### 体内只有功能获得，因果方向是单向的

动物实验只做了 mimics 给药（Figure 2、3、7e、7j），没有 antagomir、inhibitor 或基因敲除小鼠。功能缺失只在 HUVEC 中完成（Supplementary Fig. S2、S4）。因此"内源性 miR-181a-5p/3p 具有抗动脉粥样硬化作用"这一命题，在体内只被"多加一点会更好"支持，没有被"减掉会更差"支持；后者恰恰是排除过表达非特异效应的关键对照。加上前面提到的单剂量与单一递送方式，本文在体内层面能支持的结论是"外源补充 miR-181a-5p 或 -3p 可减轻 apoE−/− 小鼠的斑块负荷"，而不是"内源 miR-181a 是动脉粥样硬化的保护因子"。

### 结论边界

细胞层面的证据链相对完整：两条链分别经荧光素酶报告基因（含种子序列突变体）定位到 TAB2 与 NEMO 的 3′UTR，并用 Ad-TAB2/Ad-NEMO 回补、p65 核转位、IκBα 与 IKKβ 磷酸化时程把上下游串起来，Figure 6 的时程设计（15、30、60、90 分钟）与 Figure 7 的突变体对照都属于规范做法。可支持的结论是：在 HUVEC 中，miR-181a-5p 与 miR-181a-3p 分别经 TAB2 与 NEMO 抑制 TNF-α 诱导的 NF-κB 激活与黏附分子表达。体内层面只能支持"补充任一链可减少斑块面积"，不支持"协同"，也不支持把该轴写成动脉粥样硬化的治疗策略——后者还缺剂量、递送、安全性、功能缺失与在体靶点验证。

### 无法核实（需补充材料）

- 腺病毒 Ad-TAB2/Ad-NEMO 插入片段是否含 3′UTR 与感染复数；
- 体内单次与累积给药量、血清核酸酶稳定性与组织分布；
- 低剂量组与剂量-反应曲线；
- 斑块内炎症细胞募集的直接测定（过继转移或活体成像）；
- antagomir/inhibitor 的体内实验；
- Table S1、S2 的血脂原始数值；
- 血浆可溶性 ICAM-1/VCAM-1 与趋化因子水平；
- 5p 高表达下的转录组或靶点谱，用以解释 NEMO 蛋白的间接下降。

DeepSeek
