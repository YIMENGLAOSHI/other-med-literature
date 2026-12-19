# 干扰素诱导的 circHOMER1 抑制抗病毒天然免疫（*mBio*，2025）
证据基础：全文（*mBio*，2025；DOI: 10.1128/mbio.01497-25）

## 结论汇总

**三条最要害的问题**

1. **统计工具与比较结构不匹配（第一遍）**：全文只有 Student's t 检验，而 Fig. 4–6 的比较涉及报告基因、mimics、inhibitor、OTUD7B 过表达/敲低、NH₄Cl、IRF3 KO 等多个臂，无方差分析、无多重比较校正；体内每组 5 只，无随机化与盲法描述；病毒复制只用荧光与 RNA 拷贝判定，没有空斑或 TCID₅₀ 滴度。

2. **ceRNA 机制缺关键验证，两条机制未做贡献拆分（第二遍，最要害）**：全文检索不到 "mutant"，即未做 miR-145-3p 种子配对碱基突变后的荧光素酶复查；circHOMER1 与 G3BP1–RIG-I 这条线也只有共沉淀与共定位，无结合常数与功能上位实验。摘要同时主张两条机制，却没有在任一条被阻断的背景下检测另一条。

3. **报告层多处掉队（第三遍）**：芯片筛选未交代重复数与 FDR；除 Fig. 8 外全篇无 n；GEO 只公开了芯片（GSE296643），shRNA/siRNA 靶序列、过表达构建引物、RIP 原始数据均未提供；伦理声明无批号；正文出现 "cricHOMER1" 的基因名错拼。

**可信度评级与判断**

评级：**中偏低**。判断：**有限可引用，仅限"circHOMER1 是病毒/IFN 诱导的负调控 circRNA"这一层**。

如需引用，建议这样写："该研究通过 circRNA 芯片在 SeV 感染的 HEK293 细胞中鉴定出 circHOMER1（hsa_circ_0006916），并显示其可被 SeV、VSV、HSV-1 与 I 型干扰素诱导，在人与小鼠间高度保守；过表达 circHOMER1 抑制 SeV 诱导的 IFN-β 与 ISRE 报告基因活性、降低 IFNB1 与 CXCL10 转录并增加 VSV RNA 累积，敲低则呈相反方向；机制上，circHOMER1 与 Ago2 结合，荧光素酶报告定位了 miR-145-3p 的候选结合区，OTUD7B 升高伴随 IRF3 减少且该效应在 IRF3 敲除细胞中消失；小鼠尾静脉高压注射 circHomer1 质粒后肺炎症评分升高、多器官 Ifnb1 下降。上述结果支持'circHOMER1 负向调节抗病毒 I 型干扰素反应'，但 ceRNA 关系缺结合位点突变验证，体内递送与终点均较粗糙。"

理由要分清哪一层能站住。能站住的是"诱导性"与"双向调控"：诱导谱覆盖 RNA 病毒、DNA 病毒与 I 型干扰素三类刺激，跨人、鼠、兔的序列保守性有 CircFunBase 与 Sanger 测序支撑，过表达与敲低两个方向的表型互为镜像，且在 HEK293T 与 H460 两种细胞里重复。这一层足以支撑"circHOMER1 是干扰素刺激基因来源的负反馈 circRNA"。

需要打折的是机制层。ceRNA 的判定缺三步：种子突变、miRNA inhibitor 对 circRNA 效应的逆转、胞内拷贝数比较；G3BP1–RIG-I 那条线缺定量与上位实验。两条机制并列写进摘要，会让读者以为二者都被证明，实际都停在"与之一致"。

还需要点明一处措辞问题：Importance 与 Conclusion 里的 "essential for immune homeostasis""therapeutic target for viral infection and autoimmune diseases" 没有任何自身免疫模型或干预实验支撑，属于对体外抑制剂实验的外推。引用时应删去这两句所代表的主张。

## 无法核实清单

- 芯片实验的生物学重复数、检验方法与 FDR 校正；
- 除 Fig. 8（每组 5 只）以外所有体外实验的重复次数；
- 小鼠品系、周龄、性别、体重、接种途径、人道终点与生存/体重数据；
- 炎症评分的判读者人数与是否盲法；
- miR-145-3p 结合位点突变实验（文本中不存在）；
- circHOMER1 与 miR-145-3p 的胞内拷贝数比较；
- 结合常数或竞争实验（G3BP1–RIG-I 线）；
- shRNA/siRNA 靶序列与编号对应、过表达构建引物、RIP 原始数据；
- 病毒株的 GenBank 号与实验当天的实测滴度；
- 动物伦理批号与批准日期；
- 同行评审是否公开、轮次与审稿人；
- 期刊分区与影响因子。

## 最关键的三条修改建议

1. **补 ceRNA 的判定性实验并拆分两条机制**：构建 miR-145-3p 两个候选种子位点的突变型 circHOMER1 报告基因，比较野生型与突变型的荧光素酶抑制；用 miRNA inhibitor 逆转 circHOMER1 过表达的效应；在 miR-145-3p 敲低或 OTUD7B 过表达背景下检测 G3BP1–RIG-I 共沉淀，给出两条通路的相对贡献。

2. **把病毒学读数升级为滴度并规范体内实验**：补空斑试验或 TCID₅₀ 测感染性颗粒，给一步生长曲线；体内交代接种途径、随机化与盲法、动物数量依据，补体重与生存曲线，并设空质粒与高压注射对照以排除递送本身的急性期反应。

3. **补齐可复现要素**：芯片分析写明重复数与 FDR；所有图注标注 n；在 GEO 或补充材料公开 shRNA/siRNA 靶序列、过表达构建的背剪接位点引物、RIP 与 Western blot 原始数据；补伦理批号；修正 "cricHOMER1" 的拼写，并把 Importance/Conclusion 中 "essential for immune homeostasis""therapeutic target" 等表述降级为待验证的推测。

DeepSeek
