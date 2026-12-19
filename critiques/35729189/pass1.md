# 抗 HER2 scFv-CCL19-IL7 重组蛋白抑制胃癌体内生长（*Scientific Reports*，2022）
证据基础：全文（*Scientific Reports*，2022；DOI: 10.1038/s41598-022-14336-1）

## 第一遍：研究方法与统计

### 动物模型使用 NOD/SCID 小鼠而非人源化免疫系统小鼠，免疫浸润的真实性存疑

Methods 里作者写"To evaluate the humanized immune system in NOD/SCID mice, the phenotype of CD45 positive memory associated PBMCs ... was detected"——这意味着他们用 PBMC 注射重建了 NOD/SCID 小鼠的人源化免疫系统。但 NOD/SCID 小鼠的免疫系统完全缺陷，注射 PBMC 后重建的是短期、不稳定的 human immune system，而非可长期维持的模型（如 NOG 或 NSG 小鼠支持 PBMC 长期 engraftment）。更关键的是，作者观察到"immune cell infiltration into tumor tissues"但没有报告：肿瘤里浸润的是什么类型的细胞？CD3+ T cells？CD19+ B cells？CD56+ NK cells？CCL19 是 T cells 和 DCs 的趋化因子，但 PBMC 重建模型中 DCs 的 engraftment 非常差——如果肿瘤里没有 DCs，HCI 的 CCL19 部分就无效。文中只做了 CD45+ 总细胞的 IHC，没有 CD3/CD19/CD56 的具体分型。

### 细胞毒性实验的 E:T 比和对照组设置

文中做了 E:T = 5:1、10:1、20:1 三个比例的 CCK-8 cytotoxicity assay。但方法学描述里没有说明：PBMC 与 HCI protein pre-incubation 了多长时间？HCI protein 的最终浓度是多少？Trastuzumab 组的 PBMC 是否与 HCI 组用了同一批供体？每个 E:T 比做了几个独立生物重复？Cell Counting Kit-8 的读板时间点？此外，NCI-N87（HER2 positive）和 SGC7901（HER2 negative）两个细胞系——SGC7901 作为 negative control 是否被 CCK-8 实验包含？文中的图表只展示了 NCI-N87 的结果，没有 SGC7901 的对比，这意味着"HER2 特异性"这一关键 claim 没有被完整展示。

### 体内 xenograft 模型的每组样本量未明确

Methods 里写"The treatment was repeated once a week"但没有报告肿瘤 xenograft 实验的每组 n 值（每只 NOD/SCID mouse 注射多少个？每组多少只？NS group vs Trastuzumab group vs HCI group？）。Figure 5 的肿瘤生长曲线只展示了数据点和 SEM，没有图注里的 n 值。这使得肿瘤抑制效应（文中声称"tumor growth was significantly inhibited in HCI group"）的统计功效完全无法判断——如果每组只有 3–4 只，那么"显著"可能来自某只动物的异常表现。

### HCI fusion protein 的表达和纯化效率未报告

Methods 写"protein samples from the lysates of HCI-293T cells were purified by an ion exchange chromatography column"，但没有报告：表达水平（上清 vs 细胞裂解？多少 mg/L culture？）、纯化效率（最终得到多少 mg protein？纯度是多少？）、Western blot 结果是否显示 HCI fusion protein 的正确分子量（scFv ~30 kDa + CCL19 ~10 kDa + IL7 ~16 kDa + linker × 3 ~5 kDa = ~61 kDa）。Figure 2 的 Western blot 只展示了 anti-His tag 的条带，但没有 ladder、没有标注分子量、没有 show that the protein runs at the expected size——这使得"成功表达正确 HCI fusion protein"的核心 claim 缺少最基本的验证。

### Linker 的选择依据

文中使用 G34S linker 连接三个蛋白（scFv-CCL19-IL7）。G34S 是一个人工设计的 linker（33 个氨基酸 + Serine），其灵活性和 protease resistance 没有在本文中被论证——三个蛋白是串联的，中间 linker 的长度和序列直接影响每个蛋白结构域的正确折叠（scFv 需要正确的 VH-VL pairing、CCL19 需要正确的 beta sheet fold、IL7 需要正确的 helical structure）。文中没有做任何结构验证（如 circular dichroism、SEC、cryo-EM）来证明 HCI fusion protein 三个结构域都正确折叠、且 CCL19 和 IL7 保留了趋化因子和细胞因子活性。

### 无法核实（需补充材料）

肿瘤 xenograft 实验的每组 n 值和独立重复数；肿瘤浸润免疫细胞的具体分型（CD3/CD19/CD56 IHC 或 flow cytometry）；NOD/SCID 小鼠 human immune system 重建的 engraftment 水平（PBMC CD45+ percentage at sacrifice）；HCI fusion protein 的表达水平、纯化效率、SDS-PAGE 和正确分子量验证；G34S linker 的结构功能论证；细胞毒性实验的独立生物重复数和统计学检验方法——这些决定"重组蛋白有效且可进一步开发"的关键信息，正文均未提供，本批判无法核实。

DeepSeek
