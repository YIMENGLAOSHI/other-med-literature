# 石家庄市颗粒物短期暴露与精神障碍住院的生态学相关（*Scientific Reports*，2023）
证据基础：全文（*Scientific Reports*，2023；DOI: 10.1038/s41598-023-37279-7，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 入院次数不是发病风险，正文的"risk"用错了对象

摘要末句写"Short-term exposure to PM2.5 and PM10 can be associated with an increased risk of daily hospital admissions for MDs"，结论写"short-term particulate pollution has a positive correlation with the daily hospital admission for mental disorders"。前者用了 risk，后者用了 correlation，两个词指向不同的量。生态学时间序列估计的是每日入院计数的率比，其分母是"当天该城市所有可能入院者"，而这个分母在文中从未出现：既没有两个医院的覆盖率，也没有常住人口或参保人口的分母。没有分母就无法谈风险，只能谈"每日入院数的相对变化"。这个区别在解释"男性与老年人效应更强"时尤其要紧——男性与老年人的入院率可能因为就医行为、家庭照护与医保报销差异而不同，与真实发病风险的变化不是一回事。

### 效应修饰的结论建立在区间重叠之上

摘要写"the effect modification by sex or age is statistically significant, with males and the elderly (≥ 45 years) having a stronger effect"，Discussion 又写"this effect was more pronounced in men and over 45 years of age. The results were consistent with past studies. Other research had shown that female patients were more vulnerableto PM."最后一句自己承认文献结论相反。Table 3 的四个估计分别是男性 1.37%、女性 0.90%、<45 岁 0.92%、≥45 岁 1.21%，四个 95% 置信区间彼此大幅重叠。在没有交互项检验、且检验公式在方法中缺失的情况下，把"点估计更大"写成"效应修饰显著"，是把描述性差异升格为统计结论。更值得注意的是年龄分组：以 45 岁为界，而讨论引用的城市研究用的是 65 岁；本文的 ≥45 组包含中年与老年两个差异很大的群体，与"老年人更敏感"的解释并不对应。

### 与同城既往研究的比较把分母差了一个数量级

Discussion 写"our findings suggested that the cumulative effect ... (excess risk, ER) 1.18% (95% CI 0.63–1.73%) for every 10 μg/m3 increase in PM2.5 concentration ... which were significantly higher than the results of Song et al.. They showed that for every unit increase in PM2.5 and PM10 concentrations (both lag02), the daily admissions for mental disorders increased by 0.48% (95% CI 0.18–0.79%) and 0.32% (95% CI 0.03–0.62%), respectively."本文的单位是每 10 μg/m3，对方写的是"每单位增加"。若对方的"单位"指 1 μg/m3，则换算到 10 μg/m3 后为 4.8%，高于本文的 1.18%，作者的"显著更高"结论正好相反；若对方的"单位"也是 10 μg/m3，则两边可以直接比较，但 1.18% 与 0.48% 的两个区间（0.63–1.73 与 0.18–0.79）虽然不重叠，仍需说明比较的是同一滞后窗口（本文 lag01、对方 lag02）与同一结局定义。文中两种可能都没有澄清，也没有做任何统计检验，却用"significantly higher"下了判断。

### 用长期暴露的机制解释短期入院

`## Discussion` 中有一整段篇幅描述 PM2.5 与双侧额上回、额中回、内侧额叶皮质体积下降、白质体积减少、少突胶质细胞与髓鞘降解、脑总量下降、隐匿性脑梗死、神经元凋亡与血脑屏障损伤，并以"Long-term exposure to PM2.5 may hasten gray matter loss in elderly women"作结。本文的暴露窗口是 lag0 到 lag7 天，结局是当天或数天后的入院计数；灰质体积与髓鞘完整性不可能在七天内因颗粒物暴露而变化。这段机制叙述属于长期暴露文献，与本文设计不匹配，读者容易误以为本文提供了生物学机制的证据。短期入院的合理机制应是症状急性加重、炎症因子、自主神经功能与睡眠干扰，而这些都没有被测量。

### "没有阈值"是从曲线形状看出来的

`## Single-pollutant model analysis` 写"Both the curves of PM2.5 and PM10 tended to alinear trend, indicating that there was no threshold for the association between PM2.5 or PM10 and daily hospitalization for mental disorders."判断依据是 Fig. 4 与 Fig. 5 两条暴露—反应曲线的视觉形状，没有阈值模型拟合、没有分段回归、没有对分段点做检验。在 6 天累积窗口的平滑曲线上，置信带宽度未被报告，"线性"与"无阈值"只是目测结论。这一判断在讨论中被进一步用于支持"污染无安全下限"的政策含义，超出了图形能承载的证据。

### 两个医院的样本不能代表石家庄，标题却写"in Shijiazhuang"

`## Data collection` 写明数据来自"the First Hospital of Hebei Medical University and the Third Hospital of Shijiazhuang, both of which were general hospitals in Shijiazhuang"，并给出全市常住人口"10.39 million"，但没有给出这两家医院精神科床位数、年出院量占全市的比例。10,709 例分散在 6 年，平均每年约 1,785 例，与一个千万人口城市的全部精神障碍住院量相比很可能只占一小部分。选择偏倚的方向不明确：这两家医院若承担了特定区域或特定支付方式的患者，其入院的时间分布会跟随医院自身的排班、床位与节假日安排，而不是城市人口的发病节律。标题与摘要都写"in Shijiazhuang"，读者会把它当作城市层面的估计。

### 亚型结论方向不一致，且被选择性解释

结果段写"there was no statistically significant difference between PM10 and anxiety and related disorders"，而 Discussion 写"Positive associations between PM2.5 or PM10 and anxiety admissions were found in a Chinese multicity case-crossover study ... These results differed from ours and could be attributed to differences in sample size and air pollution levels."本文焦虑障碍的日均入院仅 0.39 例（Table 1），这个量级下"无显著差异"几乎必然，属于把握度不足，而不是"无关联"的证据。同理，"schizophrenia and other primary psychotic disorders"日均 1.49 例，也未达显著。用"样本量差异"解释与他人的不一致，却不把同样的标准用于解释自己的阴性结果，是双重标准。

### 生态学谬误之外还有暴露错分

作者在局限性中承认"this study was an ecological design study and could not avoid the ecological fallacy"以及"Estimating the average level of pollutants in the city to estimate the average exposure level of the population would result in certain errors, without considering the impact of indoor pollutant PM2.5."这些承认是到位的。但暴露错分在此类设计中不是随机噪声：石家庄冬季取暖期室内外浓度差、居民户外活动时间、空调与净化器使用都随时间系统变化，且与季节、节假日、就诊行为相关。个体暴露的经典误差会让效应估计趋向零，非经典（与结局相关的）误差则可能制造出正向关联。本文没有使用任何空间或时间上的暴露加权，也没有利用个体住址信息（若医院信息系统中有）。

### 无法核实（需补充材料）

两个医院精神科的年出院量与全市总量的比值；入院是否包含急诊留观与日间病房；同一患者 6 年内的入院次数分布；ICD-10 编码是否由精神科医师复核；石家庄 2014–2019 年间精神卫生服务供给（床位、医师、医保政策）的变化；春节等长假对入院的周期性影响是否被控制；污染物与气象数据的完整率。以上均无法从正文核实。

DeepSeek
