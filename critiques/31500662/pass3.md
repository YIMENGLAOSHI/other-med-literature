# 显著影响蛹期辐照蚊虫剂量-反应的关键因素鉴定（*Parasites & Vectors*，2019）
证据基础：全文（*Parasites & Vectors*，2019；DOI: 10.1186/s13071-019-3698-y）

## 第三遍：写作、报告规范与可复现性

### 核心前提靠未发表数据与个人通讯支撑
低氧的成立方式写作 "by allowing depletion of oxygen by respiration through the cuticles of the contained pupae, as was seen by Zhang (unpublished data)"；蛹密度 160 只/1.5 mL 的选择写作 "This pupal density was selected according to observations by D. Zhang"；讨论中的推断又写 "(Zhang et al., personal communication)" 与 "(Zhang et al., unpublished data)"。也就是说，本文最核心的自变量如何在管内形成、为什么用这个密度，其依据都不在可核查的文献里。对一篇以"方法标准化"为目标的论文，这种依赖尤其不合适：读者无法复核密度选择，也无法复核耗氧速率的量级。值得对比的是，作者在剂量学上坚持必须逐一验证实际接受的剂量，却在氧张力上接受推定值；同一篇里两套标准并存，读者自然会怀疑前者是否也被放宽。

### 氧水平的关键数字引自一个工程计算网站
正文在定义低氧时写 "using water, which is known to have an O2 level of 8% and lower at temperatures over 25 °C, (https://www.engineeringtoolbox.com/air-solubility-water-d_639.html)"，讨论中再次引用同一网址。该来源是通用工程计算页面，给出的是淡水在特定温度下的空气溶解度，既非本实验用水（含盐、含有机物、含蛹）的实测值，也不是溶解氧饱和度读数。用网页换算值代替测量，与前文对剂量学"必须逐一验证实际剂量"的严格标准形成明显落差。若要保留这一数字，至少应给出实验用水的温度、盐度与实际溶氧读数，或改用密封容器顶空取样加氧电极的测量。

### 图注给出的剂量与 Methods 不一致
Methods 写 "The treatment groups of the 4 strains of Ae. aegypti, (and 2 strains of Ae. albopictus) were irradiated at 40 Gy"，Fig 2 图注同样写 "No difference was observed following irradiation at 40 Gy"；但 Fig 3 图注写 "No difference was observed following irradiation at 30 Gy"，而结果段对此只写 "P = 0.14, Fig. 3"。体型实验在 Methods 与结果中都是 30 Gy，Fig 4 图注却写 "No difference was observed following irradiation at 40 Gy"。三处图注与正文的剂量对不上，而剂量是全文唯一被反复强调必须精确的参数。三处中，Fig 3 与 Methods 的差别（30 Gy 对 40 Gy）会直接改变地理来源不影响敏感性这一结论的适用剂量；Fig 4 的图注可能只是笔误，但读者无法分辨。实际影响是：只读 Fig 3 图注的人会以为白纹伊蚊是在 30 Gy 下比较的，而这与 Methods 的 40 Gy 相差三分之一剂量。

### 表格与上标字母的呈现使读者难以逐行核对
Table 1 的每个数值都带 a 至 e 的上标字母，但表注只写 "Values followed by different superscript letters are significantly different (P < 0.05)"，未说明检验是 Tukey 还是别的校正；正文又给出 Bonferroni 校正后的 P < 0.0033（用于寿命的 log-rank）。两套显著性口径（0.05 与 0.0033）在同一篇文章内并存而未在表注中区分。Table 2 的均值寿命列与 50%/90%/100% 减员天数列在版面上与行标签分离，Table 3 的孵化率列同样出现错位，所据文本无法确定每个数值归属哪一行——这一点属于排版或抽取层面，但直接影响可读性。建议每张表下方补齐检验方法与校正方式，并让上标字母与正文 P 值一一对应，否则读者只能靠猜测把表格读回去。

### 数据可得性只有"合理请求"一句
"Availability of data and materials" 写 "The datasets used and/or analyzed during the present study including all dosimetry reports are available from the corresponding author upon reasonable request"。没有公开的孵化计数原始表、没有剂量学胶片读数、没有各批次的温湿度记录，也没有统计分析脚本（文中提到使用 R v.3.5.2、GraphPad Prism v.5.0 与 Excel v.16.0，但未给任何模型公式或代码）。本文的卖点是"可复现的辐照规范"，数据却恰恰不可复现。对以标准化操作为目标的论文，最低要求应是公开剂量学胶片读数与各批次的孵化计数表，而不是把它们留在作者手中。同一句还写 "including all dosimetry reports"，等于承认这些材料存在却未公开。

### 文字与作者贡献段的粗糙处
作者贡献写 "HY, HM, JJ, DC and WM and carried out the experiments"，出现重复的 "and"；正文多处把 "radiosensitivity" 拼作 "radiosensitvity"（摘要与背景各一处）；"A total of 40 male pupae were kept for emergence" 与前句 "50 pupae per treatment" 的关系未说明（是随机取 40 只还是另有淘汰）。参考文献编号在抽取文本中与正文引用错位（正文引用 3–15、41、45，列表顺序被排版打散），本批判无法逐条核对引文与论点是否对应。本文读者主要是昆虫不育技术的一线操作者，这类细节会直接影响他们按文中流程复现的可行性。

## 版本与同行评审状态

所据文本为 BMC 出版版 PDF，标注 2019 年 1 月 28 日收稿、9 月 3 日接受、卷 12 文章号 435，采用 CC BY 4.0 许可，含完整参考文献与作者单位（第一单位为 FAO/IAEA 昆虫害虫防治实验室）。版式内没有版本号，没有勘误或更正声明，也没有同行评审类型与审稿报告是否公开的说明。因此本批判只能按"已发表版本"讨论其写作与报告，无法判断接收稿与定稿之间是否存在实质修改。

DeepSeek
