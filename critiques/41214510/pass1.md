# 带状疱疹后神经痛的神经影像病灶中心及其神经生物学关联（The Journal of Headache and Pain，2025）
证据基础：全文（The Journal of Headache and Pain，2025；DOI: 10.1186/s10194-025-02204-y）

## 第一遍：研究设计与统计方法

### 同一批健康对照既建模型又做比较
方法是：先用健康对照的 GMV 拟合年龄、性别、教育年限与颅内体积的回归，算出患者的 W 分数（个体化萎缩图）；再用同一批对照的静息态数据算 246 个种子区的 FC t 图；最后把两者相关得到 GOF。随后 Fig. 1C 又用同一批对照与患者比较 GMV。也就是说，对照既提供了"正常值"的参照系，又充当了组间比较的对照组。29 例的样本既当训练集又当参照，W 分数的标准化误差与组间差异无法分离，这是本研究设计上最需要交代却完全没有讨论的一点。

### 预处理里的帧位移阈值前后矛盾
受试者排除标准写 "mean frame-wise displacement > 0.2" 者剔除；MRI 预处理一节写 "Participants with a mean frame-wise displacement (FD) exceeding 0.5 mm were excluded"。两个阈值相差 2.5 倍，读者无法知道实际用的是哪一个。头动与灰质体积、功能连接都强相关，这一处不一致直接影响结果的可信度。

### 一句没有删掉的模板文字
预处理段写着："Participants exhibiting an interquartile range (IQR) (Specify metric, e.g., of normalized GM intensity) below 0.8 were excluded."括号里是期刊模板的填写提示，原样留在了正文。这不只是笔误，它说明该段的数值质控标准从未被真正定义。

### GOF 的统计推断方式
GOF 是对每个候选区计算"W 分数体素图"与"FC t 图"的 Spearman 相关系数，再对 34 名患者的 GOF 做单样本 t 检验。相关系数经 Fisher 变换后才近似正态，文中未说明是否变换；更要紧的是，同一受试者脑内相邻体素高度自相关，把体素当作独立观测会严重高估自由度。作者在基因表达与神经递质两步用了 spin test 与 1000 次置换，唯独在产生核心结论的这一步没有用空间置换检验。

### 两套显著性标准混用
Fig. 2A、2C 的脑图写"regions significantly linked to IDpain (p < 0.05)"，即未校正；而 Fig. 2E 的热图写"asterisks represent significant correlation after FDR"。同一张图里，脑图按名义 P、热图按 FDR，读者会误以为两者证据强度相同。实际搜索空间是 246 个脑区乘九个以上临床与睡眠量表，按名义 0.05 计，期望假阳性在百量级。

### 正文与图注对同一张散点的描述不一致
Fig. 2B 在正文中写作"rostral temporal thalamus 与 IDpain 相关（r = 0.405, p = 2.1 × 10⁻²）"，同一张图的图注却写"inferior parietal lobule（rostroventral area 40）与 IDpain 相关（r = 0.405）"。相关系数与 P 值完全相同，区域名不同，二者必有一处错。这一处恰好是支撑"丘脑与疼痛量表相关"的关键面板。

### 效能是事后算的
正文写"statistical power ranges from 0.5 to 0.8"。用观察到的效应量反算效能，等于把结果当作真值，属事后计算；反过来看，0.5 这一数值本身就意味着有一半机会漏掉真实关联，而作者仍据阳性面板作解释。研究开始前没有样本量估算，也没有对 34 例这个数字给出任何依据。

DeepSeek
