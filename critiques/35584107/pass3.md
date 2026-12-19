# iNOS 对维持大鼠抗日本血吸虫感染的 Th1/Th2 应答与细胞因子/趋化因子产生是必需的（*PLoS Neglected Tropical Diseases*，2022）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2022；DOI: 10.1371/journal.pntd.0010403，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 伦理批号的位置上写着一个 973 项目编号

`Ethics statement` 一节的原话是"All animal work was approved by the Laboratory Animal Use and Care Committee of Sun Yat-Sen University under license number 2012CB53000"。2012CB53000 是"国家重点基础研究发展计划"（973 计划）的编号格式，不是动物伦理许可证号；同一段还写"conformed to the Chinese National Institute of Health Guide"，机构名称也不完整。动物伦理声明的作用是让读者能核对批准范围与批准时间，一个填错类型的编号会让这项核对彻底失效。与此并列的还有一处覆盖不全：实验用到了"infected rabbits"（虫卵"isolated and purified from the livers of infected rabbits"），但伦理声明只笼统写"All animal work"，没有说明兔的使用是否在同一份批准之内。

### 全文没有报告规范声明，也没有随机化与盲法的交代

ARRIVE 清单所列的关键条目在本文中系统性缺席：动物如何分配到 WT 与 KO 组（基因型决定，无需随机，但同一基因型内部的取材顺序未写）、组织学定量是否盲法（IOD 由谁测、是否知道分组）、是否有预设的排除标准（灌注未回收到虫的个体如何处理）、样本量如何确定。Fig 5C、5E 与 Fig 6D、6F 的定量都基于"integrated optical density（IOD）"，这是最容易被判读者主观影响的读数，而正文只写"All sections were imaged using an automatic slide scanning system"，没有说选取哪些视野、每个样本几张切片、是否由两人独立判读。数据可得性方面，正文结尾的"Supporting information"之后直接进入 `## References`，没有任何数据集、原始图像或分析代码的存放说明；本文的原始流式文件与组织切片图像若有公开仓库，读者无从得知。

### 时间点在方法与结果之间没有对齐

血清细胞因子测到 12 周（"at 0, 1, 4, 7, and 12-weeks post-infection"），肝组织 qPCR 与免疫组化取材于 7 周（"sacrificed at 7 weeks post-infection"），肝纤维化染色展示 7 周与 12 周（"Liver sections were stained with Masson's Trichrome at 7- and 12-weeks post-infection"），蠕虫灌注只到 7 周，肺肉芽肿模型则是感染后 7 天与 14 天。四套时间轴并存，正文没有一张表把它们对齐，读者要自己拼出"哪一天测了什么"。这在讨论里造成了实际后果：肝纤维化加重用的是 12 周的数据，而解释它所用的虫卵产量、肝内细胞因子与趋化因子都来自 7 周，两者相隔五周，其间虫体负荷与排卵量都可能已经改变。

### 图注承担了结论，也承担了本该在方法里的信息

Fig 7 的图注写"When iNOS is present in rats, T-cell immune responses were rapidly activated ... these immune effects mediated by iNOS lead to rapid elimination of schistosome, inhibition of worm development, and no typical egg-granuloma formation in rats. Therefore, schistosomiasis does not cause death in rats."这是一段完整的机制叙述，被放在示意图的图注里，用词比结果部分更肯定（"lead to""Therefore"）。同一篇里，Fig 1C 的结果段写"the infected KO rats developed significant granulomatous inflammation and fibrosis in the liver ... compared with infected WT rats"，图注则写"Red arrows indicate the granulomas"，即 WT 组同样存在肉芽肿；而摘要与讨论反复使用"no typical egg-granuloma formation in rats"这一表述。两处并不必然矛盾（"typical"留了余地），但读者需要自己判断 WT 大鼠肝内那些被红箭头指出的结构算什么。

### 标注与术语的细节错误

Fig 1B 的标尺写作"Bar = 3.52mm"，三位有效数字对一个显微镜标尺而言既无必要也无法核对；Fig 1C 写"Bar = 100 um"，单位应为 μm。Fig 5A 的肝脏 qPCR 只测了 TGF-β1（引物表列出的也是 TGF-β1），而 Fig 5B、5C 的免疫组化用的是 TGF-β3 抗体，正文却把两者合并成一句"the expression of IFN-γ, IL-10, TGF-β3, and IL-6 at the periphery of granulomas in KO rats were significantly lower"，读者会以为 qPCR 也测了 TGF-β3。`Scanning electron microscopy` 一节出现"infected mice"，而方法中没有任何小鼠实验。摘要里的"the first description of the immunological and pathological profiles in iNOS-KO rats infected with S. japonicum"是一个优先权声明，正文没有给出检索依据。这些单条都不影响结论方向，但它们集中出现，说明最后一稿没有做过一次图表与正文的交叉核对。

### 摘要里的"显著下降"只在体外再刺激那一步成立

摘要在描述核心结果时写"a significant decrease in S. japonicum-elicited Th2/Th1 responses and cytokine and chemokine-producing capability in the infected iNOS-KO rats"。回到结果段，Fig 4C 与 4D 的原话是"No significant difference was observed in the blood, LN, and spleens between infected WT rats and infected KO rats (P>0.05)"——即感染后两组动物体内产生 IFN-γ 的 CD4+ T 细胞频率并无差异；IL-4 那一侧也只有血中升高、淋巴结与脾未见显著（"the significant increase of IL-4-producing CD4+ T cells frequency was only found in the blood but not in the LN and spleens"）。真正出现"显著低于"的是离体脾细胞经 SWA 刺激 48 小时后的上清浓度（Fig 4E、4F）。也就是说，摘要里的"significant decrease"描述的是体外再刺激的能力，而读者第一遍读摘要时会理解为体内应答的下降。两者不是同一件事：体内频率反映循环中的细胞构成，体外上清反映细胞在最强刺激下的分泌潜能。摘要没有区分，正文也没有在讨论里把这个区别点出来。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：PLoS 系列通常在文末给出数据可得性与资助段落，而本抽取文本在"Supporting information"之后直接进入参考文献，这两个段落是否存在于原文无法核实。

DeepSeek
