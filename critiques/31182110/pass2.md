# 糖尿病中升高的激肽释放酶结合蛋白通过诱导巨噬细胞 M1 极化损害创面愈合（*Cell Communication and Signaling*，2019）
证据基础：全文（*Cell Communication and Signaling*，2019；DOI: 10.1186/s12964-019-0376-9）

## 第二遍：证据强度、偏倚与结论边界

### 分泌型 serpin 到巨噬细胞之间没有任何一步被实验连接
KBP 被定义为 "a plasma protein mainly synthesized and secreted by the liver"，全文使用的干预是腹腔注射重组 KBP（20 mg/kg/d）、人源 KBP 转基因小鼠与 KBP 中和抗体。从"血中浓度升高"到"巨噬细胞 M1 极化"之间，缺少最基本的一环：没有 KBP 在巨噬细胞表面的结合测定（饱和曲线、解离常数）、没有候选受体或结合蛋白的敲低、没有区分膜受体信号与胞内摄取。Fig 8 把效应归因于 M-CSF 与 MCP-1 上调，但这两者是 KBP 处理后的下游读数，同样不提供受体环节。缺少这一步，"KBP 直接作用于单核-巨噬细胞"就仍是假设，而全文的因果语言（"KBP promoted the recruitment and M1 polarization"）已经把它当成结论。

### Hes1 抑制 CYLD 只有过表达与相关性，没有转录直接的证据
全文的机制枢纽是 "Hes1 downregulated CYLD, a negative regulator of NF-κB signalling"。实际证据有两块：KBP 处理后 CYLD 蛋白下降（Fig 7e），Hes1 过表达后 NF-κB 通路被激活（Fig 7f）。CYLD 是 Hes1 直接转录靶点这一说法引自 T 细胞白血病的既有工作，本研究没有做 Hes1 对 CYLD 启动子的 ChIP，没有做 CYLD 的回补（在 Hes1 过表达背景下重新表达 CYLD 应当取消 NF-κB 激活），也没有做 CYLD 敲低模拟 KBP 效应。少了这三个实验，"Notch1→Hes1→CYLD→NF-κB"是由文献拼接的假说，而不是本文测出的通路。退一步说，即便补上 ChIP，还需证明抑制发生在转录层面（CYLD 的 mRNA 水平或启动子活性），而 Fig 7e 只有蛋白条带。

### 作者自己报告的阴性结果没有进入模型
Fig 7a 的 PROMO 预测与 Additional file 6: Figure S6B 的 ChIP 都指向 Hes1 结合 iNOS 启动子，但 S6C 的双荧光素酶结果是阴性——"the transcription of iNOS was not activated by Hes1 in 293 T cells"。作者据此把 iNOS 的转录激活改由 NF-κB 承担，可是 NF-κB 直接结合 iNOS 启动子的证据在本研究中始终没有出现（Fig 7a 只是预测），JSH23 的效果（Fig 7b–e）只能说明通路参与。一处被明确报告的阴性结果，最后以"间接通路"的名义绕开，读者难以判断这是数据驱动的转向，还是模型的事后修补。从写作角度看，这一段本可以处理得更透明：把 S6C 的阴性结果与 NF-κB 的替代路径并列交代，明说本研究未证明 Hes1 直接激活 iNOS，比用一句 "Since Hes1 could not activate iNOS expression directly" 带过更可信。

### Notch 依赖性只有 DAPT 一支药
DAPT 是 γ-分泌酶抑制剂，除 Notch 受体外还影响多种 I 型跨膜蛋白的切割，脱靶面广；全文没有 Notch1 的敲低或敲除，也没有 DAPT 的体内给药。siRBP-Jκ 与 siHes1 只把通路往下推了一步，仍不能把 DAPT 的效应锁定在 Notch。相比之下，抗体中和（Fig 2e、2f）与转基因/重组蛋白（Fig 2a–d）是两条独立的功能线，"KBP 延缓创面愈合"这一较窄的命题因此比通路命题结实得多。若要保留 Notch 的因果地位，成本最低的做法是在 RAW264.7 中做 Notch1 敲低，观察 KBP 诱导的 iNOS 升高是否被削弱；该实验不需要动物，也不增加伦理负担。

### 人体浓度与小鼠给药之间没有剂量桥接
患者血浆 KBP 处于 6.4 至 25.9 μg/mL 量级，小鼠侧用的是 20 mg/kg/d 腹腔注射重组蛋白，或"generated as previously described"的人 KBP 转基因小鼠（构建方式引旧文，未给拷贝数、启动子与表达水平）。全文没有报告 KBP-TG 小鼠的血浆 KBP 浓度，也没有报告抗体组给药后游离 KBP 被中和的比例。于是"转基因小鼠出现表型"与"DFU 患者 25.9 ± 14 μg/mL"是否处在同一剂量区间无从判断，20 mg/kg/d 是否属于药理超载也无从判断。另一个相关缺口是给药时相：抗体自创面前 3 天开始、连续 15 天，而小鼠创面愈合的关键窗口在前 7 天，两组在第 3 天是否已经分开，图中没有单独标出。

### 临床关联的因果方向与混杂都未处理
Fig 1 是横断面设计：DFU 患者 KBP 更高，也可能因为 DFU 本身（感染、炎症、卧床、肾功能下降）导致 KBP 升高。KBP 作为 serpin 家族的急性期样蛋白，其水平受炎症状态影响，而 DFU 正是慢性炎症状态；没有纵向随访，没有对 CRP、白蛋白、eGFR 的校正，也没有在创面局部测量 KBP。因此"KBP 升高导致愈合延迟"在人体一侧只有时间上不可分的同时性关联。若要支持因果，最有价值的是一个纵向设计：在 DFU 患者入院、治疗与愈合各时间点重复测 KBP，看基线水平是否预测 4 周与 12 周的愈合结局。

### 结论边界
本文能支持的最小命题是：在 130 例横断面血浆样本中，KBP 与单核细胞计数在糖尿病合并 DFU 者中更高；在小鼠中，全身给予 KBP 延缓全层皮肤创面闭合，阻断 KBP 加速糖尿病小鼠愈合，并伴随创面 M1 标志物下降与 F4/80 阳性细胞增多。它不能支持的是"KBP 经 Notch1/Hes1/CYLD/NF-κB 轴诱导 M1 极化"这一完整通路（缺受体、缺 CYLD 的直接转录证据、缺回补），也不能支持"阻断 KBP 可治疗 DFU"——全文没有感染控制、缺血、愈合质量（抗张强度、瘢痕）与长期结局的终点，也没有在任何模型中检验 KBP 阻断与现有 DFU 治疗的联合。

### 无法核实（需补充材料）

- KBP 在巨噬细胞表面的结合实验或受体鉴定；
- Hes1 结合 CYLD 启动子的 ChIP、CYLD 回补与 CYLD 敲低实验；
- NF-κB p65 结合 iNOS 启动子的直接证据；
- Notch1 敲低/敲除与 DAPT 的体内给药；
- KBP-TG 小鼠的血浆 KBP 浓度与转基因拷贝数；
- 抗体治疗后游离 KBP 的比例；
- 患者 CRP、白蛋白、eGFR 等混杂因素的校正结果；
- 创面局部 KBP 的测量；
- 感染、缺血与愈合质量终点；
- 纵向随访数据。

DeepSeek
