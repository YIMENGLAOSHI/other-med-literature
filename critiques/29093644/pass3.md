# 藏红花素联合顺铂对食管癌KYSE-150细胞的协同抗癌作用（*Cancer Cell International*，2017）
证据基础：全文（*Cancer Cell International*，2017；17:98；DOI: 10.1186/s12935-017-0468-9）

## 第三遍：写作、报告规范与可复现性

### 方法与结果的浓度数字不一致

Materials and methods里写顺铂浓度梯度是"0.25, 0.5, 1, 2, 4, and 8 μg/mL"，而联合实验用的是"2 μg/mL of cisplatin"；Fig. 1b的图注也写"combined 200 μmol/L crocetin and 2 μg/L cisplatin"——注意这里出现了"μg/L"这个单位，比μg/mL低了1000倍。是图注笔误（应为μg/mL），还是真的用了μg/L？如果是μg/L，那顺铂在联合实验中的浓度就是2 ng/mL，比它在MTT里的"最小有效浓度2 μg/mL"低了1000倍，整个实验设计就不可理解。Fig. 2的图注同样写"0.2 μg/L of cisplatin"，而Methods的凋亡检测里写的是"0.2 μg/mL of cisplatin"。这三处（Methods正文0.2 μg/mL vs Fig. 2图注0.2 μg/L vs Fig. 1b图注2 μg/L）的数字与单位不一致，在没有原始实验记录的情况下，读者无法判断实际用的是什么浓度。对于需要精确复现的细胞实验，这种不一致是致命的。

### 表格与图注的自明性不足

Table 2的列标题排版出现了"Group"列重复，左侧一个Group列头对应C+D和Crocetin两个实验组，右侧又有一个Group列头对应DDP组，且mean difference、p值、CI三列的左边界与右边界严重错位（PDF抽取后几乎看不清每个p值属于哪一组比较）。正文写"the difference suggested that crocetin combined with cisplatin exerts a synergistic effect"，但Table 2里C+D对Crocetin的mean difference是-13.31a（24h），对DDP是-36.17a（24h）——这个"a"标代表"significant at 0.05 level"，但C+D vs Crocetin的p值列在PDF抽取里被截断到了"−"，读不出具体数值。图注方面，Fig. 2的Annexin V/PI染色图注写"scale bar = 100 μm"，但没有标注每个panel对应哪个实验组；Fig. 3e的Rh123荧光强度分析标注了error bar（mean ± SEM），但没说n值；Fig. 5、Fig. 6、Fig. 7的Western blot图注都写"*p < 0.05 compared with the control group; #p < 0.05 compared with the combined crocetin and cisplatin group"，但没说明用的是什么post hoc检验，也没说明比较矩阵里具体包含了哪些两两对比。

### 数字内部一致性问题

结果节里写"the percentages of apoptotic cells were (19.87 ± 3.48), (9.87 ± 0.20), and (4.99 ± 0.38) %"，分别对应联合组、crocetin组、cisplatin组。但Fig. 2c（Annexin V染色图注里提到的panel c）标注的是"C + D"组，而Fig. 2没有panel c的具体数值——读者只能从正文知道三组凋亡率，但不知道control组的凋亡率是多少。如果control组的凋亡率是5%左右（一般细胞系在不加药情况下的自然凋亡率），那cisplatin 0.2 μg/mL单独处理后的凋亡率4.99%几乎没有升高，说明0.2 μg/mL这个浓度完全无效。但联合组的19.87%又比单独组都高——这就回到了pass1里指出的浓度矛盾：一个单独无效的顺铂浓度，为什么与crocetin联合后就能让凋亡率翻倍？如果control组凋亡率是10%，那cisplatin 0.2 μg/mL就已经有了一定效果（从10%降到4.99%？不对，凋亡率应该从低到高），那联合组19.87%就可能是crocetin（9.87%）+ cisplatin（~5%）的简单叠加。无论哪种情况，control组的凋亡率缺失使得对"联合效应是否为协同"的所有判断都缺乏基线。

### 数据可得性声明弱且无实质

Availability of data and materials声明写"The authors declare that the data supporting the findings of this study are available within the article"——但全文的原始数据只有Table 2（部分）、Fig. 1–7（图中显示的曲线和Western blot带），没有任何补充材料。Western blot的原始条带（uncropped blots）没有提供，Annexin V计数的原始视野图像没有提供，MTT的96孔板读值没有提供。对于需要复算的统计结果（如ANOVA的F值、post hoc的精确p值），正文给出的只有"p < 0.05"或"p < 0.001"这样的档位，没有精确p值，也没有误差棒的分母（n值）。数据可得性声明的正确做法应该是：补充材料里提供所有uncropped Western blot、原始读值表、统计检验的完整输出，或者将原始数据存入公共仓库（如Zenodo、Figshare）。本文的声明在规范层面没有达标。

### 伦理声明与利益冲突的形式合规，但内容为空

Ethics approval写"Not applicable"——因为是体外细胞实验，确实不需要伦理审批，但作者没有说明KYSE-150细胞系的来源是否经过认证（JCRB Osaka Japan，这个来源是正规的，但没有鉴定报告），也没有说明是否做了STR鉴定。Competing interests写"none"——这在基础研究里是常见的，但作者的Funding部分列了6项基金，没有利益冲突声明中的标准措辞（"the funders had no role in study design, data collection and analysis..."）。此外，作者贡献里写"TO and YQ participated in the statistical analysis"，但全文没有任何统计软件版本（只说SPSS 16）、统计方法的具体参数（如LSD的显著性水平是多少、有没有做正态性检验和方差齐性检验），统计分析的透明性不足。

### 结论使用了超出数据范围的形容词

Conclusion里的最后一段："our study clearly indicated that combined crocetin and cisplatin exhibits a synergistic effect and can provide a potential treatment for EC patients"。这里的"clearly indicated"和"potential treatment for EC patients"是全文最需要限制语的地方，却没有。正文没有做任何能证明"协同"而非"相加"的量化实验，也没有做任何能支持"potential treatment"的正常细胞毒理或体内实验。合适的措辞应该是："our in vitro study observed enhanced anti-proliferative and pro-apoptotic effects of crocetin combined with cisplatin in the KYSE-150 esophageal cancer cell line, involving upregulation of p53/p21 expression"。

### 无法核实（需补充材料）

所有uncropped Western blot原始条带图；MTT实验各时间点的原始96孔板读值（OD 570 nm）；Annexin V/PI染色的原始显微镜图像及每个视野的细胞计数；Rh123荧光强度分析的原始Image-Pro Plus输出；统计检验的完整输出（ANOVA的F值、自由度、精确p值、post hoc的置信区间）；KYSE-150细胞系的STR鉴定报告；crocetin和顺铂的实际实验浓度（确认μg/mL还是μg/L）——正文及可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有peer_reviewed记录。所据文本来自Biomed Central出版的PDF版本（含期刊排版页眉页脚、DOI: 10.1186/s12935-017-0468-9、Article number: 98、接收日期2017年10月19日）。期刊Cancer Cell International为开放获取期刊，其同行评审类型在出版流程页面标注为"double-blind"，但本文正文中没有声明同行评审流程细节（如审稿人数量、是否经过多轮修改）。PDF版本显示为最终出版稿，未见预印本或勘误记录。本文接收至在线发表的间隔较短（从Received到Accepted约6个月），无法通过公开渠道核实是否存在未在PDF中体现的版本差异。

DeepSeek
