# Eva1a 敲除通过损害自噬导致心力衰竭快速发生（*Cell Death & Disease*，2017）
证据基础：全文（*Cell Death & Disease*，2017；DOI: 10.1038/cddis.2017.17）

## 第一遍：研究方法与统计

### 心脏肥厚的主证据在正文与图注之间互斥

结果节写 "the heart weight/body weight (HW/BW) ratio was dramatically higher in the Eva1a-deficient mice than in the other groups (Figures 3a and b)"，讨论也重复 "the heart weight/body weight of Eva1a-deficient mice showed a significant increase"；但 Fig. 3b 的图注原文是 "The ratio of heart weight to body weight (HW/BW) did not significantly differ between Eva1a-deficient mice and the other mice (**P<0.01, n=9)"。同一句话里既有"无显著差异"的判断，又标着 P<0.01 的显著性符号。这不是修辞问题：若 HW/BW 无差异，则"心脏肥厚"只剩横截面积（n=4）与 ANP/BNP 的 qRT-PCR（n=5）两项支撑，而 HW/BW 是判断肥厚最常用的整体指标；若 HW/BW 确有差异，图注的否定句就是错的。两种情形下读者都无法确定 n=9 的这组数据究竟支持哪一边。

### 四组设计只用了两组之间的 t 检验

材料与方法写明"Eight-week-old ... mice"被分为基因型（Eva1af/fCre+ 与 Eva1af/f）与处理（tamoxifen 与 vehicle）交叉的四组，正文多处写 "the other groups"（复数），说明作者自己知道有四组。但统计节只写 "Differences between groups were compared using Prism 5 ... with unpaired two-tailed Student's t-test"，没有任何方差分析、没有多重比较校正，也没有说明"the other groups"是把 vehicle 组与 tamoxifen 对照组合并后与 KO 组比较，还是取其中一组。四组同时存在时把三个对照合成一个比较对象，会同时引入合并方差与选择比较的问题；而在 14 天、7 天、3 天、给药前一天四个时点上各做一次独立 t 检验，既不处理同一批动物的重复测量结构，也不控制四次的族错误率，时间×基因型的交互作用更是完全没有检验。

### 每个图的样本量从 3 到 10 不等，误差用 SEM 呈现

Fig. 2a 的生存曲线 n=10，Fig. 2c–2e 的超声 n=8，Fig. 3b、3c 的器官重量 n=9，Fig. 3d 的细胞横截面积 n=4，Fig. 3e、3f 的 ANP/BNP n=5，Fig. 4b 的胶原面积 n=4，Fig. 4c–4f 的纤维化基因 n=6，Fig. 5b、5c 的免疫印迹定量 n=4，Fig. 5g 的 ATP n=3，Fig. 6b–6g 的磷酸化定量 n=3。统计节声明"means±S.E.M."，于是 n=3 的 ATP 与磷酸化数据以标准误呈现，误差棒只有标准差的三分之一左右，视觉上把组间差异放大。对 n=3 的数据用 SEM 并无不可，但在同一篇文章里让 n=3 的柱状图与 n=10 的生存曲线共享同一套"P<0.05"的标记，读者很难分辨哪些结论建立在三只动物上。

### 生存曲线没有置信区间，且后续时点存在幸存者偏倚

Fig. 2a 只写 "***P<0.0001, n=10"，没有给中位生存、风险人数、删失规则，也没有给组别之间的风险比。n=10 若指每组 10 只，则 KO 组在 28 天内死亡过半、对照组零死亡，log-rank 的 P 值可信；若 n=10 是总数，则每组只有 5 只，结论的稳健性完全不同，而文中没有澄清。更实质的问题是时点设计：超声在给药后 3、7、14 天各测一次，KO 小鼠从第 3 天起陆续死亡，因此第 7 天与第 14 天被超声到的 KO 小鼠是"活到那一天的幸存者"。在这种删失与死亡交织的设计里，第 14 天的 EF 与 LVID-d 反映的是存活亚组的状态，而不是该组整体的病程；作者把三个时点的数值并列描述为时间演变，等于让幸存者替死亡者发言。

### 敲除效率只报"显著下降"，没有残余蛋白的定量

作者用 Southern blot 确认缺失（Fig. 1d），用 RT-PCR 与免疫荧光确认表达下降（Fig. 1e、1f），正文的措辞是 "Eva1a gene and protein expression levels were significantly reduced"。显著降低不等于缺失：若心肌中仍残留一定比例的 EVA1A 蛋白，则表型可能是部分功能丧失的结果，救援实验的解读也会随之改变。文中没有给出残余蛋白占对照的百分比、没有 Western blot 的定量、也没有说明缺失在心脏各部位（心房、心室、传导系统）是否一致。他莫昔芬 80 mg/kg 连用 3 天的方案后附了一句 "This dose resulted in the most rapid and effective knockdown of the Eva1a gene without any cardiotoxicity"，但这句判断没有任何数据或引文支撑，而他莫昔芬与 MerCreMer 系统本身对心肌的影响是这类模型必须交代的对照信息。

### 终点测量的条件与盲法未交代

超声由 Vevo770 完成，1% 异氟烷麻醉，取胸骨旁长轴与短轴切面，"All the measurements were averaged from three consecutive cardiac cycles"。心率、体温、麻醉深度随给药后病程变化会直接影响 EF 与 FS，而 KO 小鼠在第 3 天已出现肺水肿与活动减少，麻醉耐受性必然不同于对照；文中没有报告测量时的心率，也没有说明测量者是否知晓基因型。ATP 用萤火虫荧光素酶法测 total ATP，单位写作 nmol/mg protein；在纤维化与水肿并存的心脏里，每毫克蛋白对应的心肌细胞数量已经改变，用蛋白归一化会把"细胞减少"与"每细胞 ATP 下降"混在一起。以上四点都属于测量层面，却直接决定数字的含义。

### 无法核实（需补充材料）

HW/BW 到底有无显著差异（正文与图注互斥）；每组动物数（n=10 是每组还是总数）；死亡事件的时间分布与删失规则；第 7、14 天超声时的存活只数；残余 EVA1A 蛋白的百分比；他莫昔芬本身对心功能的影响（MerCreMer+ vehicle 组的结果）；超声时的心率与测量者盲法；每毫克蛋白中肌节蛋白的比例——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
