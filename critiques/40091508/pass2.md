# IL-33 诱导的 TREM2⁺ 巨噬细胞经 CREG1-IGF2R 轴促进强直性脊柱炎的病理性新骨形成（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202500952，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 相关性占了证据的大半，"必需"只由两个不特异的模型支撑

本文的结构是：单细胞与免疫荧光显示 TREM2⁺ 巨噬细胞在新骨部位富集（相关），Trem2 敲除与巨噬细胞清除显示新骨减少（必要性），共培养与重组蛋白显示 CREG1 促骨（充分性），最后用 shRNA 敲低把整条链串起来。真正称得上"体内因果"的只有 Trem2 敲除与巨噬细胞清除两项，而两者都不特异：前者敲的是全细胞、全组织的 TREM2，后者清的是全身巨噬细胞并连带阻断了关节炎。作者在讨论中用"preemptive depletion ... arrested the onset of arthritis"这一句来描述清除实验，这句话本身就说明了混杂的方向，却仍在新骨这一端下结论。

### IL-33 的"诱导分化"证据依赖一个跨细胞类型的基因签名

`TREM2+ Macrophage Differentiation is Induced by IL-33` 一节的核心推理是：把 IL-33 诱导的基因签名投射到巨噬细胞上，发现 CAIA 组的巨噬细胞"exhibited IL‐33‐induced gene signatures"，且 TREM2⁺ 亚群的比例最高。方法一节说明该签名来自"IL‐33 treated and control eosinophils (Bouffi et al., 2013) (GSE43660)"，即嗜酸性粒细胞的体外刺激数据。把嗜酸性粒细胞的 IL-33 反应基因集套到小鼠巨噬细胞上，前提是两种细胞的 IL-33 下游程序高度重叠，而这一点没有被验证（没有在本文的 BMDM 上先做 IL-33 刺激的转录组，再与该签名比对）。同一节的体内证据是 shIL-33 全身敲低减少 TREM2⁺ 巨噬细胞，体外证据是 IL-33 处理 BMDM 后 TREM2⁺ 比例上升且被 ST2 中和抗体阻断——这两条比基因签名投射更直接，但它们只能说明"IL-33 能让巨噬细胞表达 TREM2"，不能说明 AS 病灶里 TREM2⁺ 亚群的扩增是由 IL-33 驱动的。要证明后者，需要在 AS 组织里做 IL-33 与 TREM2⁺ 细胞的空间邻近分析，或用 ST2 条件敲除。

### STAT6 那一段自己承认了替代解释

`IL‐33 Induces TREM2+ Macrophage Differentiation Through STAT6 Signaling` 一节写"Since the phosphorylation of STAT6 may be induced by various cytokines, such as IL‐4 and IL‐13, which in turn may be mediated by IL‐33, there is a need to further elucidate the intrinsic connection"，随后用 shIL-33 敲低后发现 IL-4 与 IL-13 的表达也下降，于是把结论写成"IL‐33 not only directly promotes STAT6 phosphorylation but also indirectly promote it in vivo by regulating the IL‐4/IL‐13 pathway"。这段数据的实际含义是：IL-33 敲低同时降低了 IL-4 与 IL-13，因此 STAT6 磷酸化的下降完全可能由 IL-4/IL-13 减少解释，"直接"这一半没有任何体内证据支撑（体外只用 ST2 抗体阻断了 IL-33 的作用，没有排除 BMDM 自身分泌的 IL-4/IL-13）。AS1517499 是 STAT6 上游 JAK 通路的抑制剂，对 IL-4/IL-13 通路同样有效，用它减轻新骨不能区分"IL-33→STAT6"与"IL-4/IL-13→STAT6"。

### 从 CAIA 到 AS：模型与部位的双重跨越

`Discussion` 的局限性处写"as no animal model completely mimics all aspects of the disease ... the pathological processes and sites of new bone formation are not identical to those in AS patients"，态度诚实。但差距比这句话更大：CAIA 是抗体诱导的急性关节炎，主要表型在踝与后爪，病程以周计；AS 是慢性、轴性、以骶髂关节与韧带附着点为主的人类疾病，病程以年计。本文在 CAIA 的"hind paw"上测新骨，在人的"spinal ligament"上测细胞与蛋白，两端的解剖部位并不对应；`Figure 3A` 与 `Figure 3B` 把小鼠后爪与人体韧带并排放，容易让读者以为是同一部位的验证。此外，AS 患者全部接受了截骨手术，属疾病晚期、已有严重畸形的人群，其韧带组织中的巨噬细胞浸润很可能反映的是终末期重塑而非早期发病机制。

### TREM2⁺ 巨噬细胞的"促骨"与"抗炎"角色没有分开

TREM2 在髓系细胞上的经典功能是吞噬与抑制炎症，TREM2 缺失通常导致炎症加重。本文的数据却是 Trem2 敲除后新骨减少，且没有报告敲除组的炎症评分是否升高。若 Trem2-KO 小鼠的关节炎更重而新骨更少，那就意味着"新骨"与"炎症"在这个模型里可以解耦，这会是一个很有价值的发现；若敲除组炎症也减轻，则与文献方向相反，需要解释。`Figure 3C–G` 只给了 µCT 与 OSX⁺/OCN⁺ 细胞数，没有给临床评分、踝关节厚度或组织学炎症分级，读者无法判断 Trem2 敲除到底改变了炎症还是改变了成骨。

### 人体部分的组间差异可能来自手术方式

非 AS 对照取自"correction of scoliosis or spinal decompression of thoracic or lumbar stenosis"，这两类手术的取材部位（胸腰段减压时的黄韧带、棘间韧带）与 AS 截骨部位（常为颈胸段后凸矫形）在机械负荷、韧带厚度与退变程度上都不同。本文用"age‐ and sex‐matched"一句话带过匹配，却没有给出两组的年龄、性别、取材节段与标本重量。`Figure 1H` 只是取材示意图，`Figure 1I` 的 H&E 用红圈标出"pathological new bone"、红星标出"uncalcified ligaments"，这些标注由作者目视完成，没有影像或病理的独立判读。

### 从"潜在靶点"到治疗的距离

摘要与讨论都把 IL-33 与 CREG1 写成"potential therapeutic targets"，并提到"IL‐33 has been targeted in several clinical trials for conditions such as asthma, chronic obstructive pulmonary disease, and atopic dermatitis"。这些试验针对的是过敏性疾病，与骨形成的安全性问题（IL-33 阻断是否影响骨稳态）无关；本文也没有报告任何长期给药的安全性数据，AS1517499 以 10 mg/kg 每日腹腔注射 4 周，没有体重、肝肾功能或免疫抑制的监测。对一个以"阻止脊柱强直"为目标的靶点，这类安全性信息比疗效信号更关键。

### 无法核实（需补充材料）

Trem2-KO 组的炎症评分与关节肿胀；TREM2 缺失对巨噬细胞吞噬与抗炎功能的影响；IL-33 与 TREM2⁺ 细胞在 AS 组织中的空间关系；IL-33 签名在巨噬细胞上的适用性验证；人体两组标本的节段、重量与退变分级；AS1517499 与 shRNA 的长期安全性数据。以上均无法从 PMC 正文 HTML 核实。

DeepSeek
