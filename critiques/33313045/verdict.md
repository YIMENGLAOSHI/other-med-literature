# 肠道菌群调控日本血吸虫感染小鼠的肠道病理损伤（*Frontiers in Medicine*，2020）
证据基础：全文（*Frontiers in Medicine*，2020；DOI: 10.3389/fmed.2020.588928，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **共居实验每个条件只有一个笼子，笼效应与处理完全共线；而抗生素本身是免疫调节剂（第一遍发现，最要害）**："For the cohousing experiment, normal mice and mice infected with 15 cercariae each were housed in one cage or housed separately ... (n = 4–5 per group)"，单笼饲养意味着无法把"共居"与"笼内微环境"分开；抗生素那条线的组合是"0.2 g/l ampicillin, 0.2 g/l metronidazole, 0.1 g/l vancomycin, and 0.2 g/l neomycin"持续 7 周，全文没有无菌鼠或"抗生素 + 菌群回补"对照，因此"病理减轻来自菌群缺失"这一因果判断缺一个必要的替代解释排除。

2. **alpha 多样性的方向在正文里自相矛盾，而结论只取了其中一侧（第一遍发现，最要害）**："The average OTU numbers were 372 and 302 in nromal group and infected group"，但"For alpha diversity analysis, Shannon index (3.67) and ACE index (344.11) in the infected group were higher than those in normal group"，紧接着却写"All the data indicated that the diversity of the gut microbiota was reduced"。三项指标两项相反，正文没有讨论这个格局（少数类群极度扩张伴随稀有种减少），直接给出"多样性降低"的定性结论，再以"Bacteroides 从 3.04% 升到 23.8%"作为支撑。

3. **IL-10 的 qPCR 引物正反向序列完全相同，而 IL-10 是两条核心结论之一（第一遍与第三遍共同发现，重要）**：`Real-Time qPCR Detection` 列出"IL-10 (forward 5′-GGAAGACAATAACTGCACCCACT-3′ and reverse 5′-GGAAGACAATAACTGCACCCACT-3′)"，同一段 23 个碱基既是正向又是反向。而 Fig 4C 与 Fig 7C 报告的 IL-10 mRNA 升高，正是"菌群耗竭或转移促进抗炎因子"这一结论的关键读数。同时，Fig 1 至 Fig 7 的图注里没有一处写 n、误差棒定义与检验方法，全文也未出现小鼠总数。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写："该研究在 BALB/c 雄性小鼠（每鼠 15 条尾蚴、感染 7 周）中报告，广谱抗生素耗竭肠道菌群后，肠道虫卵肉芽肿与纤维化面积减小，肠内 IL-4、IL-5、IL-13 下降而 IL-10、TGF-β 升高，虫负荷、虫长与产卵量无变化；将正常鼠与感染鼠同笼饲养也观察到方向相同的肠道病理减轻。抗生素与共居各自只有一个笼级重复，菌群数据未给出登录号，作者据此提出菌群参与调控肠道病理的假设。"

理由：本文的立论方式是有想法的。把"删除菌群"（抗生素）与"置换菌群"（共居）两条方向不同的干预并置，并且都得到肠道病理减轻的结果，比单一干预更难用偶然解释；更关键的是，作者守住了两个必要的阴性对照——抗生素不影响虫体发育与生殖（"no difference in the reproductive systems was observed between the two groups"），共居也不改变虫数与组织内虫卵数（"there were no significant differences in worm counts and the number of eggs deposited"）。这两条把"病理减轻只是虫少了"这一最容易被想到的替代解释排除掉了，是本文最扎实的部分。肠内 Th2 下降、IL-10/TGF-β 上升的配套变化方向也自洽，且 mRNA 与蛋白两个层面一致。

压住评级的是三件事。第一是设计的可归因性：单笼共居加上未排除抗生素的免疫调节作用，使"菌群"这个中介始终没有被干净地分离出来。第二是数据层面的可核对性：IL-10 引物正反向相同、图注无 n、无数据登录号、ALT 与 AST 被写成同一个酶名，这些都让"按本文所述去重复"变得不可能。第三是叙述层面的过度概括：alpha 多样性明明有两项指标上升，却写成"降低"；肝脏与肠道的不对称用一个未测量的"过滤功能"解释掉；讨论开头说菌群的作用"has not previously been addressed"，与引言里引用的 Zhao 等工作冲突。

需要留一分肯定：在 2020 年的血吸虫—菌群交叉领域，把干预做到"耗竭 + 共居"两套并用、并且逐项核对虫负荷与产卵量的研究并不多。这篇文章的问题集中在执行与报告，而不在问题本身。若把笼级重复补上、把 IL-10 引物更正重跑、把 16S 数据入库，它的结论会比现在稳得多。

另有一处证据分布值得单列，因为它影响读者对整篇文章的第一印象：本文的核心病理证据有相当比例被放进补充图。肝与肠的基线病变在 `Supplementary Figures 1A–F`，"肝脏仅轻微改善、ALT/AST 无差异"在 `Supplementary Figure 2A–D`，抗生素组肝脏五种细胞因子在 `Supplementary Figure 3`，共居组六个属的逐一比较在 `Supplementary Figures 4A–F`，共居组肝脏细胞因子在 `Supplementary Figure 5`。正文对这些只写了"slightly ameliorated""remission was not obvious in the liver"这类没有量化的转述。读者若只看正文与主图，会得到"肠道受益、肝脏基本无变化"的定性印象，却无法知道差多少；而这个"差多少"恰恰决定了本文的应用价值——如果肝脏纤维化只减轻一点点，那么"菌群作为血吸虫病治疗靶点"的提法就该被限制在肠道病变上。更矛盾的是，一条支撑"细胞因子变化来自菌群而非抗生素"的关键阴性对照（正常鼠加不加抗生素的细胞因子基线无差异），作者用"(data was not shown.)"一笔带过。补充材料的定位应当是"支撑细节"，而不是"主要结论的唯一载体"。

**无法核实清单**

- 每组实际动物数、总购鼠数与共居实验的笼数；
- 病理与免疫组化定量的判读者、盲法与切片取样规则；
- IL-10 引物的真实序列与 qPCR 扩增效率、熔解曲线；
- 16S 数据的登录号（声明称"可在本文中找到"，正文无编号）；
- 抗生素对宿主免疫的直接效应（无无菌鼠或回补对照）；
- 共居实验中正常鼠的病理与免疫结局；
- 肝脏菌群载量、门静脉内毒素（"过滤功能"解释的依据）；
- 正常鼠拟杆菌门/厚壁菌门比值 0.8 与 2.8 的差异来源；
- ARRIVE 所需的样本量依据、随机化方法与排除标准；
- 资助信息（本次抽取文本中未见）。

**最关键的三条修改建议**

1. **把笼作为统计单位重做共居实验**：每个条件至少 3 个独立笼、每笼 2–3 只，用混合效应模型把笼作为随机效应；同时报告同笼正常鼠的病理与免疫读数，使"双向转移"的结论完整。抗生素那条线补一组"抗生素 + 正常菌群回补"，或改用无菌鼠，以分离菌群缺失与抗生素免疫调节两种效应。
2. **更正并重跑 IL-10 的 qPCR**：给出 IL-10 的正确正反向引物、扩增效率与熔解曲线；若 Fig 4C 与 Fig 7C 的 IL-10 数据基于现有引物，应撤回并重做。同时补齐七张图的 n、误差棒定义与检验方法，把 alpha 多样性的三项指标一并报告并解释方向不一致的格局。
3. **修正报告层面的硬伤**：`Data Availability Statement` 必须给出实际的 SRA/GEO 编号；把"Alanine transaminase (ALT) and alanine transaminase (AST)"改为 aspartate transaminase；把"the role of the gut microbiota has not previously been addressed"改为与引言一致的表述（前人报告了菌群改变，本文报告干预后的病理改变）；统一正文与 Fig 5 图注的比较对象（应为 infected vs normal，而非 vs "separately housed groups"），并更正 nromal、hamatoxylin、examed、exihibited、schisosomiasis 等拼写。

DeepSeek
