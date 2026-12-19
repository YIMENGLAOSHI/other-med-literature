# SARS-CoV-2 感染与疫苗接种人群中对沙贝病毒属的广谱交叉中和抗体（*NPJ vaccines*，2024）
证据基础：全文（*NPJ vaccines*，2024；DOI: 10.1038/s41541-024-00997-8，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两组血样的采集时点不对等，"感染强于疫苗"的比较先天不可比

正文交代，73 名康复者血样取自"2 months after ancestral SARS-CoV-2 (GenBank: NC_045512.2) infection"，89 名接种者取自"2 weeks after receiving a standard two-dose inactivated vaccine regimen"。这两个时点在抗体动力学曲线上不在同一相位：感染后两个月通常已进入下降段，两剂灭活疫苗后两周则接近峰值。作者随后依据 Fig. 1C、1E 写出"vaccination of inactivated vaccines elicited relatively lower frequencies and titers of cross-nAb responses to both 1a and 1b pseudotyped sarbecoviruses compared with SARS-CoV-2 infection"，把时点差异与免疫原差异合并在一个比较里。方向上看，把接种组也推迟到两个月只会让差距更大，因此结论未必错；但支撑它的不是同一时间尺度上的两个组，读者无从判断差距中多少来自疫苗性质、多少来自采血那一天。两批人还分属邵阳与郴州两地、两套招募渠道，除健康对照写了"Sex- and age-matched"之外，康复者与接种者之间没有年龄、性别、病情严重度或采样间隔的任何匹配与校正，全部两组比较只用 Mann–Whitney U 一项检验。

### 加强针的两组采样间隔相差近五倍，fold-increase 却被并列

Fig. 3D 图注把时间写得明白：康复者接种后血浆采于第三剂后"15-201 days after third dose administration (median=118; IQR = 22-151)"，接种者加强后血浆采于"14–92 days after a third booster dose (median=20; IQR = 18–24)"；基线也不在同一时点——康复者为发病后"248-387 days"(median=377)，接种者为两剂后"271–307 days"(median=276)。正文随后列出两串倍数：康复者接种后对八种假病毒升高 6.71、2.36、5.48、2.29、16.12、6.52、2.8、4.74 倍，接种者加强后升高 10.68、1.5、9.12、11.57、1.07、3.59、2.73、3.08 倍，并进一步判断"Vaccination in convalescents showed the highest enhancement of neutralization titers against SARS-CoV-1, while administering a third vaccine to vaccinees resulted in maximum promotion against GD18"。中位间隔 118 天对 20 天，抗体又处在各自不同的衰减阶段，这种横向比较没有解释力。

### 倍数写成组均值的比，配对检验却做在个体差值上

正文的措辞是"the average neutralization titers of COVID-19 convalescents increased by 6.71-...-fold"，即两个组均值之比；而 Fig. 3B 图注声明用"Paired t-tests"检验接种前后差异，检验对象是个体内对数滴度差的均值。两者在数学上不是同一个量：只有当每个个体的变化方向与幅度一致时，均值之比才接近个体倍数变化的中位数。作者既未给个体倍数的分布，也未给任何区间，读者无法判断 16.12 倍这个最大值是由少数强反应者拉高，还是普遍现象。

### 同一批配对样本，两处图注给了两种检验

Fig. 3B 写"Paired t-tests were employed to examine the differences in neutralization titers pre- and post-vaccination"，而同一张图的 C、D 两个面板写"For C–D, the Mann–Whitney U test was employed to examine the differences pre- and post-vaccination for COVID-19 convalescents and pre- and post-booster vaccination for vaccinees"。Mann–Whitney U 是独立两样本检验，用在同一个人的前后两次测量上会丢掉配对信息，n=25 时效能损失尤其明显。中和滴度用配对 t、抗体亲和力指数与广度用秩和检验，两套处理并置在同一图注里，既无理由也无敏感性分析。

### 显著性符号有三套映射，全文没有一处精确 P 值与效应量

统计节写"*, P < 0.05; **, P < 0.01; ***, P < 0.005; ****, P < 0.001"；Fig. 1 图注写"*, P < 0.05; **, P < 0.001; ***, P < 0.001; ****, P < 0.0001"，其中 ** 与 *** 同为 P<0.001，两档符号失去区分意义；Fig. 3 图注又写"*, P < 0.05; **, P < 0.01; ***, P < 0.001; ****, P < 0.0001"，恢复到常规刻度但与统计节不一致。三种刻度并存，读者无法把图上的星号还原成阈值。八种病毒×两个队列、广度×八种滴度的 Spearman 相关，均无多重比较校正，也没有任何 95% 置信区间。

### IC50 报到了测试浓度下限以下

方法写单抗中和"starting with a 100 μg/mL dilution ... for 12 dilutions"，按二倍稀释计，第 12 管浓度约为 100/2^11≈0.049 μg/mL。而 Fig. 5C 与摘要给出 SCM12-61 的 IC50 下限为 0.001 μg/mL，比最低测试浓度低约五十倍。这类数值不可能直接测到，只能由四参数曲线外推，其可靠性取决于上下平台是否到位与拟合模型，而正文既未说明拟合方法，也未给 R² 或各点重复数。

### 单点浓度筛选定下了后面所有分母

"42.3% (116/274) of mAbs displayed neutralizing activities to SARS-CoV-2"这句话来自"a primary neutralization screening (10 μg/mL antibody concentration)"，是单浓度、单点判定，没有曲线、没有 IC50、没有复孔数说明。此后的 33 株又以这同一个单点结果为入选项。单点筛选里落在边界上的克隆只需轻微读数波动就会被改判，42.3% 与随后 18.18% 都建立在这个未复测的判据上。作者也没有报告该浓度下抑制率的分布，读者看不出这 116 株里有多少是"刚好过半"。

### ELISA 的阳性阈值落在稀释系列的空档上

方法写血浆"Two-fold serial dilutions of plasma, starting from a 1:20 dilution"，按此梯级可达到的滴度为 20、40、80、160、320、640……；而 Fig. 1 图注把阳性线定在"endpoint titer = 400"，并写"a value of endpoint titer > 400 was considered positive"。400 不在二倍系列上，实际起作用的分界只能是 640（或 320 与 640 之间的插值），正文未说明端点滴度是实测孔还是插值。这类细节本身不大，但它决定了 Fig. 1B、1C 里每一个阳性率的分子，而阳性率正是全文第一组结论的数字载体。

### 无法核实（需补充材料）

补充表 1–9 的逐样本内容（供者年龄性别构成、康复者病情分型、接种与采血间隔、每人每种病毒的滴度）；370 株单抗来自多少名供者、每人贡献多少株；Fig. 1B–E 与 Fig. 3 的独立实验次数（图注只写"technical triplicates"）；IC50 拟合所用软件与模型；单抗重轻链可变区序列的登录号；任何活病毒中和或动物保护数据。以上信息在 PMC 正文 HTML 与可见图注中均不存在，本批判无法核实。

DeepSeek
