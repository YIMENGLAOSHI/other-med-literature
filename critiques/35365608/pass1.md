# 肠道菌群产生的三甲基-5-氨基戊酸抑制脂肪酸氧化并加重心肌肥厚（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-29060-7）

## 第一遍：研究方法与统计

### 小鼠给药时程在方法节内部就写成两个数

"Experimental animals" 一节先写 "Starting at 6 weeks of age, wild-type male C57BL/6J mice were fed an HFD (45% of calories from fat; Cat: D12451) or CD (10% of calories from fat; Cat: D12450H) for 8 weeks along with the indicated interventions"，紧接着同一节又写 "After 12 weeks of HFD feeding, blood samples were drawn from mice"。Results 与 Fig. 3、Fig. 4、Fig. 5、Fig. 6 的图注一律写 "12 weeks"，Fig. 3 正文段落亦写 "twelve weeks"。若 8 周是预饲期、12 周是总时长，则方法节第一句的表述错误；若 8 周就是终点，则结果节全部写错。这不是措辞问题：HFD 喂养时长直接决定心肌肥厚的基线程度、决定 TMAVA 的累积暴露量，也决定"12 周才出现 EF 下降"这一时间判断能否成立。读者按方法节复现实验，会得到一个与论文不同的模型。TAC 亚实验的时序同样只有一句 "treated with TMAVA (m/v%) in the drinking water for 2 weeks, were subsequently subjected to transverse aorta constriction"，连浓度都漏了量纲。

### 饮水给药达到的小鼠暴露量与人群体液水平不在同一量级

Results 写 "the plasma TMAVA level was significantly elevated (9.52 μM vs. 113.5 μM)"。人队列的四分位切点是 "Q1 ≤ 0.300; Q2 = 0.300–0.472; Q3 = 0.472–0.742; Q4 > 0.742"，正文与 Fig. 1 图注均未标单位；全文唯一给出浓度单位的定量方法在 "Quantification of TMAVA" 一节，用的是 μM。若切点单位为 μM，则小鼠血浆 113.5 μM 是最高分位阈值 0.742 的一百五十倍以上，"0.325% (m/v%)" 饮水给药属于典型的超生理暴露。作者用来对冲这一点的是 "TMAVA level in human heart tissue was also measured ... with TMAVA concentrations of 33.8 µM, 7.99 μM, and 2.4 µM, in three random HF heart samples"，并据此写 "within the levels achieved pathophysiologically"。但这是三例心衰患者的心肌匀浆，没有对照心脏，没有同批小鼠心肌 TMAVA 测定，血与组织两个隔室被直接互推。三例、无对照、跨隔室，支撑不了"生理可达"这一句，而这句话正是整条"菌群代谢物→心肌"链条合理性的前提。

### 组学与离体实验的样本量不足以支撑逐条通路结论

Fig. 4g 与 Fig. 5g 的线粒体呼吸测定各为 n=3；Fig. 4d 的心脏 FAO 为 n=4；Fig. 1g 的 d9-TML 动力学为 n=2；Fig. 1h 的菌体外实验为 "n = 2 and 3"；Fig. 1e 为 n=3。蛋白组一节写 "A total of 2638 heart proteins were examined, and the abundance of 457 of those proteins changed significantly"，但差异阈值、多重校正方式、每组样本量、"显著"对应的检验都没有给出，Supplementary Table 9–12 的四张富集表因此没有可复算的统计入口。脂质组为 n=6（Fig. 3p），差异脂质物种的筛选标准同样只在补充材料里。

### 同一张图的 n 与"三次重复"互相冲突

Fig. 3 图注总述 "n = 5–8/group"，逐面板却是 "n = 5 and 7"（b）、"n = 6/group"（c）、"n = 8 and 7"（i, j）、"n = 6"（k）、"n = 7 and 8"（l, m）、"n = 5 and 7"（o）、"n = 6"（p）；图注末尾另有一句 "The experiments were performed as three replications"。三件事无法同时为真：若每组 5–8 只小鼠，则"三次重复"指的是技术重复，那么统计单元应是动物而非孔，图里的误差棒含义随之改变；若"三次重复"指三次独立动物实验，则逐面板的 5 与 7 就该是三的倍数。作者没有说明统计单元，读者无法判断 t 检验的自由度从哪来。

### 两个本应平行的测量，空腹状态不一致

Fig. 3l、m 只写 "Plasma TG (l) and FFA (m) levels (n = 7 and 8)"，未交代是否空腹；Fig. 5b 明确写 "Plasma TG and FFA levels were measured after 16 h fasting (n = 6 and 7)"。而正文用 "Fig. 5b vs. Fig. 3l, m" 来论证 BBOX 敲除与 TMAVA 处理的血脂变化 "in a fashion comparable"。甘油三酯与游离脂肪酸对禁食时长极其敏感，一处禁食 16 小时、一处不作说明，这两个数字并置为"可比"在方法学上不成立。

### 方差齐性用 F 检验筛，正态性与多重比较都没有处理

Statistical analysis 写 "two-tailed unpaired Student's t test followed by the demonstration of homogeneity of variance with an F test"，全节未提正态性检验；在 n 低至 3 的组上用 F 检验做方差齐性初筛，对分布假设的偏离本身就很敏感。同篇文章里 t 检验与 Mann–Whitney 交替出现而无选择规则：Fig. 3 的 q 面板用 Mann–Whitney，相邻的 b、c、f、g、i–m、o 用 t；Fig. 4 的 a、d 用 Mann–Whitney，c 用 one-way ANOVA，b、f、i 用 t。队列侧有四个预定义亚组（CHD、糖尿病、高血压、射血分数）、两两交互（Supplementary Table 3）、457 个差异蛋白、上千个脂质物种，全文只有一句 "P values < 0.05 were considered statistically significant"，没有任何多重比较校正的交代。Cox 模型未报比例风险假设的检验，四分位切点由同一队列的数据生成，也没有 C 统计量、NRI 或校准曲线；高血压亚组的 P 值在正文中缺失（CHD 给出 P = 0.008，糖尿病给出 P = 0.032，高血压只写 "also displayed an increased mortality risk"）。

### 卡尼汀逆转缺一个臂，BBOX 实验缺上位性检验

Fig. 6 图注写 "Mice were fed an HFD with or without 0.325% carnitine (m/v %) in the drinking water for 12 weeks in [(a–h)]"，组别只有 TMAVA 与 "TMAVA + Car"；正文与图注都没有描述"仅卡尼汀、不含 TMAVA"的组。缺这一臂，就无法区分"卡尼汀逆转了 TMAVA 的效应"与"卡尼汀本身改善了 HFD 小鼠的心功能"；作者自己也写 "the carnitine group displayed a lower EF and FS compared with the group in HFD alone"，说明逆转并不完全。BBOX−/− 一侧同样缺一步：全文没有报告 BBOX 敲除小鼠的血浆或心肌 TMAVA 浓度，也没有做 "TMAVA 处理 + BBOX−/−" 的组合。于是"TMAVA functions through BBOX"只得到"BBOX 缺失能复制表型"的支持，没有得到"BBOX 缺失取消 TMAVA 效应"的检验——前者是表型相似，后者才是通路归属。

### 无法核实（需补充材料）

学习队列中高血压亚组的实际例数（正文只指向 Supplementary Table 1）；血浆 TMAVA 四分位切点的浓度单位；457 个差异蛋白的筛选阈值、校正方法与每组样本数；脂质组差异物种的统计标准；小鼠心肌 TMAVA 浓度；Cox 模型的比例风险检验与区分度指标；小鼠随机化、分组隐藏与除组织学外的盲法记录；剔除或死亡动物数及 humane endpoint 的执行记录；卡尼汀单用组是否存在；TMAVA 处理叠加于 BBOX−/− 的数据——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
