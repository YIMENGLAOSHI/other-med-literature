# IL-33/ST2 经 CCL2 信号并激活 TRPV1 与 TRPM8 驱动炎性痛（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-08119-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注里的面板编号指向别处

`Fig. 1` 的图注写"H–I Pre-treatment of ST2 neutralizing antibody partially attenuates IL-33-induced thermal hyperalgesia (F) and mechanical allodynia (G) (n = 6-7 mice)"，描述的是 H 与 I 两个面板，括号里却写 F 与 G；紧接着"J–K IL-33-induced paw withdrawal threshold (H) and paw withdrawal latency (I) were reversed in ST2−/− male mice"又把 J、K 的内容指到 H、I。同一段图注里两处编号连环错位，读者按括号核对会得到完全不同的图。`Fig. 6P` 的数值描述也有同样的毛病：正文写"down-regulated from (252.86 ± 16.51) % in PBS group to (158.60 ± 15.57) % in AMG9810-treated group"，而 `Fig. 6O` 里 PBS 组是 123.77 ± 7.78%、CCL2 组是 264.73 ± 30.05%，"PBS group"在两个面板中指的不是同一组。

### 正文与图注对同一面板的结局类型说法相反

`Fig. 2K` 的图注写"Mechanical allodynia was partially attenuated in ST2−/− male mice in the MIA model (n = 6 mice)"，正文对应句子却是"the thermal hyperalgesia was also attenuated in ST2−/− male mice (Fig. 2K)"。同一个面板，一处说是机械痛觉过敏、一处说是热痛觉过敏，二者用的仪器与读数单位完全不同（von Frey 的克数对 Hargreaves 的秒数）。这是本篇最容易被引用者踩空的一处：若引者只读正文，会把 MIA 模型的结果写成热痛；只读图注，则会写成机械痛。

### 显著性符号的档位从第一张图起就错

`Fig. 3` 图注的符号说明是"*p < 0.01, **p < 0.01, ***p < 0.001"，也就是单星与双星表示同一个阈值；`Fig. 6` 写"*p < 0.01, **p < 0.01, ****p < 0.0001"，同样把单星定为 0.01。按惯例单星应为 p < 0.05。这类错误在 `Fig. 2`（"**p < 0.01, ****p < 0.0001, #p < 0.05, ###p < 0.001, ####p < 0.0001, p < 0.0001"）里更明显——最后多出一个没有符号的"p < 0.0001"。读者无法判断 `Fig. 6E` 上的单星究竟代表 0.05 还是 0.01，而这直接关系到"AMG9810 减轻机械痛"这一结论的强度。

### 缩写、拼写与术语的疏漏

正文至少出现五处需要校对的写法：把 substance P 写成"subsistence P"；TRPV1 写成"TPRV1"（两处）；"hindaw"缺字母；"clondronate"应为 clodronate；"NICB3344"应为 INCB3344。`Fig. 1` 图注还有一处逻辑混乱："*represents PBS vs IL-33 in WT mice, #represents ipsi vs contra or WT vs ST2−/− in the IL-33 model"，而这一段讲的是 ST2 中和抗体实验，图注却按"ipsi vs contra"解释井号。方法中的 qPCR 内参也不统一：足爪与脊髓用 β-actin，DRG 用 GAPDH，且 DRG 的引物注明"some primers were designed by another experimenter"，没有给出扩增效率。

### 报告规范、伦理与动物福利

`Animals` 一节写"Animal protocols were approved by the Institutional Animal Care and Use Committee at Sun Yat-sen University (approval number: SYSU-IACUC-2020-B1206) and conform to IASP Guidelines for the Use of Animals in Research"，有批号、有指南，这一点比同类论文规范。`Behavioral testing for nociception` 与 `Drug treatment in pain models` 两处都写"Animals were randomly assigned to each group"，后者还写"all the treatments and behavioral tests were double-blinded"，随机与盲法都有交代，应予肯定。缺口是 ARRIVE 未声明、没有样本量估算、没有说明疼痛模型的淘汰标准（如自噬行为过强或体重下降超过多少即退出），也没有交代麻醉与安乐死方式。人体部分写"Human samples were consented by the participants ... approved by ethic committee for clinical trials (approval number:2023-伦理-064)"，但只写机构为"Orthopedic Hospital of Guangdong Province"，未说明对照组的半月板/韧带标本是否属于常规手术废弃组织、是否单独取得知情。

### 数据可得性与补充材料

`## Data availability` 只有两句："The data sets generated and/or analyzed during the current study are available upon reasonable request from the corresponding author. Uncropped gel images and the gray value of the bands are provided in Supplementary Information."。未裁剪印迹与条带灰度值随文提供，属实质性的加分项；但 qPCR 的 Ct 值、行为学原始读数、电生理原始波形、人体样本的临床信息全部未公开，"upon reasonable request"是无法验证的承诺。`## Peer review` 一节写"A peer review file is available"，说明评审记录可获取，这在透明度上优于多数期刊，但正文没有给出该文件的编号或链接。补充图编号从 S1 排到 S7，正文对 S4 的引用最多，个别处（如 `Supplementary Fig. S3F`）被同时用于"CCL2 与 ST2 相关"和"软骨中 CCL2 与 IL-33 相关"两个不同结论，存在重号。

### 摘要宣称的巨噬细胞清除效应比结果走得更远

摘要写"depletion of macrophages reduces IL-33-induced pain and expression of CCL2 and suppression of tumorigenicity 2 (ST2) in hindpaw skin and inhibition of CCR2 prevents recruitment of macrophages and neutrophils"，这句话把四件事并列：痛行为减轻、CCL2 表达下降、ST2 表达下降、CCR2 抑制阻断募集。前三件对应 `Fig. 5G–J`，第四件对应 `Fig. 5L, M`，都是结果里有的。问题在表述：把"ST2 表达下降"与"CCL2 表达下降"并列会被读成两条独立效应，实际上 ST2 是 IL-33 的受体，其表达随巨噬细胞被清除而下降这件事，说明皮肤 ST2 的主要来源之一是巨噬细胞，这会反过来影响"IL-33 直接作用于感觉神经元"这一前提。摘要没有给读者任何提示，讨论里也没有处理这一含义。

### 数值散落在正文，缺少一张汇总表

全文的定量信息几乎全部以行文方式给出：IL-33 血清浓度（2.17 ± 0.410 与 2.18 ± 0.398 pg/mL）、中性粒细胞 CCL2 阳性率（17.41% 与 33.80%）、巨噬细胞阳性率（29.54% 与 48.65%）、RAW264.7 分泌量（65.4 与 803.8 pg/mL）、LTP 振幅（123.77 ± 7.78%、103.73 ± 9.54%、222.17 ± 15.33%、264.73 ± 30.05%、131.61 ± 14.58%、252.86 ± 16.51%、158.60 ± 15.57%、149.87 ± 10.30%）。八组 LTP 数字写在两段散文里，读者必须自己拼表格才能比较；而这些数字之间的对照关系（哪一组是 CCL2 单独、哪一组是拮抗剂预处理）恰恰是 `Fig. 6P` 的核心。缺少一张"分组—处理—振幅—n"的表，是本文可读性上最实际的缺陷。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码与期刊页眉页脚，因此无法据版式判断它是出版方定稿还是接收稿。`## Peer review` 一节写明"Communications Biology thanks the anonymous reviewers for their contribution to the peer review of this work. Primary Handling Editors: Connie Wong and Mengtan Xing. A peer review file is available."，可以确认经过外部匿名评审、有两位处理编辑，并且评审文件对外可得，但评审是单盲还是双盲、评审报告的具体内容，正文没有交代。正文未见预印本、勘误或版本更新声明，`## Competing interests` 为无利益冲突。元数据没有 peer_reviewed 记录，故本批判据上述一段致谢与"peer review file is available"确认已评审，其余细节无法核实。

DeepSeek
