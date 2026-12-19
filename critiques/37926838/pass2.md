# 细菌群体感应编排纵向互作以塑造口腔生物膜菌群组装（*Microbiome*，2023）
证据基础：全文（*Microbiome*，2023；11:241；DOI: 10.1186/s40168-023-01699-4）

## 第二遍：证据强度与结论边界

### 从序列同源推断功能的跳跃

全文最核心的结论链条是：在 OBMA 模型的 metagenome 中找到 QS 蛋白同源物（BLAST hit）→ 这些同源物属于 21 条 QS 通路 → 这些通路按 AP/GP/MP 阶段依次富集 → 构成纵向 QS 网络 → 该网络驱动菌群组装。问题出在第一步：DIAMOND BLASTP 找到的是"序列同源物"，而非"有功能活性的同源物"。BLASTP 的 30% identity 阈值意味着许多 hits 可能只是共享一个保守结构域折叠的远缘同源蛋白，在该细菌物种中并不承担 QS 功能——可能是催化结构域被改造过的酶、可能是失去调控功能的假基因、可能是完全不同的功能蛋白（在进化上与已知 QS 蛋白同源但走了另一条进化路径）。作者用 CDD 和 NR 注释做了二次筛选，但没有展示被保留下来的 2291 个同源物中，有多少是有完整活性结构域的、有多少是截短的、有多少在系统发育树上确实与已知 QS 蛋白聚在一起。

### "QS 网络驱动组装"的因果边界

作者在摘要、结果和讨论中反复使用"driving""orchestrates""plays a crucial role"等强因果语言。但整篇文章的实验证据是：(1) 观察性的时间序列——在 AP/GP/MP 分别观察到不同的 QS 通路富集；(2) 一次药理学干预——用 D-ribose 抑制 AI-2 信号，看到菌群组装延迟。观察性数据只能说明关联，不能说明因果——也许是菌群组装本身驱动了 QS 通路的表达变化，而不是反过来。AI-2 干扰实验提供了更强的因果证据，但这个实验只干扰了 AI-2 一条通路、只有 7 天培养（主实验是 11 天）、只有 3 个重复、没有阳性对照（比如已知能影响 biofilm 组装的代谢抑制剂）。作者预测 AI-2 干扰的后果（"Streptococcus 增殖延长、Veillonella 延迟、Prevotella/Fusobacterium 被抑制"）与观察到的结果基本吻合，这支持了其假说，但"基本吻合"和"完全预测"之间还有差距——如果换成随机的通路干扰会不会也产生类似的菌群扰动？没有对照实验就无法判断。

### 体外模型到体内组装的外推

OBMA 模型使用混合唾液（12 个健康受试者）、改良 mFUM 培养基、羟基磷灰石圆盘、37°C 厌氧培养（90% N2, 5% CO2, 5% H2）、每日换液。作者在讨论中声称这个模型"closely resemble a real oral biofilm"，依据是：(1) 观察到的菌属演替顺序（Streptococcus → Veillonella/Megasphaera → Prevotella/Fusobacterium）与人体原位菌斑的文献报道一致；(2) 同一模型曾被用于重建人类口腔生物膜。但一致的菌属演替模式不能证明一致的 QS 机制——人体口腔是一个开放系统、有宿主免疫压力、有唾液流速、有温度和 pH 波动、有食物残渣；而 OBMA 是封闭的、无宿主细胞、无空间异质性（羟基磷灰石圆盘是平整表面）、无营养限制（每日换培养基）。体外模型中观察到的 QS 网络能否在体内同样存在、同样起驱动作用，全文没有给出任何体内验证数据。

### D-ribose 作为 AI-2 抑制剂的特异性

作者引用了两篇文献（Liu et al. 2017, Cho et al. 2016）说明 D-ribose 是 AI-2 的"frequently used substrate competition inhibitor"，用于 AI-2 干扰实验。但 D-ribose 是否只抑制 AI-2、不影响其他代谢通路？D-ribose 本身是一种糖，可能被某些细菌当作碳源代谢，或者与其他代谢物产生交叉反应。作者没有在实验中检测 D-ribose 是否影响了非 QS 的代谢通路——比如是否改变了某些细菌的生长速率（独立于 AI-2 的作用）、是否与其他糖类竞争摄取、是否影响了代谢产物组成。在一个研究 QS 作为主要机制的工作中，抑制剂的特异性是关键前提。

### "Unprecedented QS network"的夸大程度

讨论中三次出现"unprecedented"——"unprecedented longitudinal QS network""more diverse and complex than ever reported""unprecedented QS network scaffolded by dominant bacteria"。但作者的 QS 数据库基于 Sigmol（26 种信号）、Quorum Peps 和 Bernard 2020 的参考列表，检索出的 2291 个同源物中有相当部分来自已知的少数几条通路（AIP、AI-2、AHL），真正的新发现是 Bacteriocin-II、Lantibiotics、AHK、HAQ、Ethanolamine、DSF 等在口腔菌群中较少被关注的通路。但"unprecedented"这个词通常用于描述首次被报道的现象或机制，而不是"覆盖面更广"。此外，21 条通路中只有 10 条有完整的合成酶-受体对（Table 1），其余 11 条只有一方——作者决定只对完整的 10 条做深入分析是合理的，但"网络"的构建依赖于合成酶和受体的共现，不完整的通路在"cross-talk"的推断中会引入不完整性。

### 无法核实（需补充材料）

BLASTP 后被 CDD 筛选丢弃的候选的数量、identity 分布；2291 个同源物中有多少是有完整催化/结合结构域的；AI-2 干扰实验中 D-ribose 是否影响了非 AI-2 通路的证据；体内口腔生物膜中 QS 通路与组装的关联数据（如果有的话）；其他通路（如 AIP、AHL）的干扰实验或敲除数据；QS 信号分子的实际浓度测定（体外模型中是否真的产生了足够的 AI-2 来介导信号传递）；OBMA 模型的技术重复性数据（不同批次、不同操作者是否能得到相同的演替模式）。

DeepSeek
