# 糖尿病中升高的激肽释放酶结合蛋白通过诱导巨噬细胞 M1 极化损害创面愈合（*Cell Communication and Signaling*，2019）
证据基础：全文（*Cell Communication and Signaling*，2019；DOI: 10.1186/s12964-019-0376-9）

## 第三遍：写作、报告规范与可复现性

### 伦理一栏写"不适用"，与正文的两类实验直接冲突
"Ethics approval and consent to participate" 一节写 "Not applicable"，而 Methods 写人体样本取自 "Ethics Committee of Sun Yat-sen Memorial Hospital" 批准、全部患者签署知情同意，动物实验另有 "approval ID: SCXK 2011–0029"。同一篇文章里"不适用"与"已批准"并存，读者无法判断哪一处是笔误。更具体的问题是编号性质：SCXK 开头的是实验动物生产/使用许可证编号格式，不是 IACUC 的动物实验方案批号，这类编号混用会让伦理审查无从追溯。人体样本部分也没有写样本采集年份与是否为剩余标本。正文也没有说明 130 例样本是否与既往 KBP 研究（引用 20、21）的人群重叠；若存在重叠，本文"KBP 在 DFU 中更高"这一结论的独立性还要再打折扣。

### 试剂记录详略落差明显，几处货号写法自相矛盾
做得好的地方应当写明：KBP ELISA 给 R&D #DY1669，M-CSF 与 MCP-1 给 RayBiotech #ELM-MCSF-1、#ELM-MCP-1，TNFα 与 IL-6 给 #DY410–05、#DY406–05，F4/80 #ab6640、iNOS #ab3523、Notch1 #4380S、Hes1 #11988、β-actin #A5441 均有货号。问题集中在同一段的两处：ARG1 抗体稀释度写作 "1200"（同文另一处为 1:200），货号在 "sc-20,150" 与 "sc-20150" 两种写法间切换。免疫荧光二抗 A21208 与 R37119 均被写成 "donkey" 宿主，而一抗分属大鼠与兔，宿主匹配的说明缺失。另一处信息缺口是二抗的稀释度与孵育条件：免疫荧光给了 1:200 与 1 h，免疫组化只写 "biotin-conjugated secondary antibody for 30 min"，未给种属与货号，Fig 3a、3c 的染色强度因此无法判断是否在同一条件下取得。同节免疫组化只写 DAB 显色 10 s、苏木素 30 s，未给封闭液、抗原修复与透化方式。

### 列了却没用到的检测项目
Methods 的 ELISA 一节列了 "mouse GM-CSF ELISA kit (R&D Systems, #MGM00)"，正文与图注中没有任何 GM-CSF 数据；Fig 5d 只报告 TNFα 与 IL-6。Methods 的 "Cell culture" 列了 THP-1、RAW264.7 与 BMDM 三种细胞，Fig 5e–g 也确有三种细胞的免疫印迹，但正文对三者的结论方向并不一致——"the expression of ARG1 was decreased or not significantly changed"，这种"或"的表述把阴性结果与阳性结果合并成一句，读者无法判断哪一种细胞里 ARG1 真的下降。同类问题也出现在 Fig 6b：图注写 "Notch1, Notch2 and other transcription factors"，而正文只讨论 Notch1、RBP-Jκ、Hes1、Hes5 与 Socs3，Notch2 的数据没有进入任何一句结论。Fig 7 的图注也只写 "Three independent experiments were employed"，未列各面板的 n 与检验方法。列而未用的条目会让读者怀疑 Methods 是模板化撰写。

### 附件编号与正文引用顺序相反
Additional files 列表中 "Additional file 7" 装的是 "Figure S1"（机制示意图），而正文对它的引用出现在讨论末段、且晚于 S2 至 S6 的全部引用。按附件序号找图的读者会先拿到示意图，后拿到数据图。Fig 5 图注写 "The M1/M2 ratios of different groups in RAW264.7 cells"，正文只写 "the M1/M2 ratios in RAW264.7 cells (Fig. 5b)"，未说明"different groups"包含哪些处理（KBP、DAPT、siRNA 等），图注与正文各自承担了一部分信息而不重叠。这类问题不影响结论，却会拖慢核对：一张图的处理组、n 与检验三项信息最好在图注内闭合，不必回正文查找。附件之间也不完全一致：Additional file 2、3、5 的图注给出 n = 3 与 * p < 0.05，Additional file 6 的 S6A 写 "n = 3; * p < 0.05 versus sicon group"，而 S6B、S6C 没有任何统计说明。

### 数字与措辞的精度不统一
Fig 1a、1b 只给出组均值与标准差（如 25.9 ± 14 μg/mL），没有任何个体散点；Fig 1c 却给出 "R = 0.48, P < 0.01" 这样的精确值，而同一篇的 Fig 2 至 Fig 8 只给星号（"* p < 0.05, **p < 0.01"），全文没有一处给精确 P 值。讨论中 "This is authoritative evidence suggesting that KBP may be a factor in the regulation of wound healing" 一句，"authoritative"用于描述自家的一组小鼠实验，与同句的 "may be" 在语气上自相矛盾，也超出证据强度。摘要结论 "KBP is the key regulator of excessive inflammation in DFUs" 使用的是定冠词式的断言，正文没有任何实验直接测量"过度炎症"这一整体状态（只有 iNOS、TNFα、IL-6 等标志物）。与措辞问题并列的是摘要末句 "provide a novel target for DFU therapy"：正文没有剂量反应、没有给药窗口、没有与标准治疗的比较，靶点验证的任何一项要素都不具备。

### 数据可得性只有一句笼统承诺
"Availability of data and materials" 写 "All data generated or analysed during this study are included in this published article and its supplementary information files"。没有未裁剪的免疫印迹原图、没有流式原始文件（Fig 3g 与 Figure S3 的 fcs）、没有 130 例患者的去标识化个体数据、没有灰度定量与图像分析脚本。Methods 中提到 "The IHC signal for F4/80 was analysed using ImageJ"，但未说明取框规则、阈值设定与是否盲法，Fig 3b、3d 的灰度统计因此无法被第三方复算。同样，Fig 2 的创面照片只有代表性图像，没有给出每只动物的原始面积曲线，而闭合率正是该图的核心读数。若把每只动物的面积—时间曲线作为 Source Data 一并提供，这一项即可补上。

## 版本与同行评审状态

所据文本是 Springer Nature 的出版版 PDF，含收稿与接受日期（2019 年 2 月 16 日收稿、5 月 22 日接受）、作者单位列表、基金编号与 CC BY 4.0 声明，结构完整度较高；但版式内没有版本号，也没有勘误或更正的痕迹。文献列表完整（编号至 47）。本批判无法据文本确认该刊对本文采用的评审类型（单盲、双盲或开放评审），也无法确认审稿报告是否随文公开，因此写作与报告层面的判断只能按"已发表版本"对待。

DeepSeek
