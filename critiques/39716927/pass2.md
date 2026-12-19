# CTSD 的 N-糖基化修饰影响结直肠癌肝转移（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202411740）

## 第二遍：机制链的可信度

### 溶酶体蛋白酶去水解线粒体酶，这一步没有区室证据

CTSD 是溶酶体天冬氨酸蛋白酶，ACADM 是中链酰基辅酶 A 脱氢酶，位于线粒体基质。本文的机制是"CTSD 蛋白酶水解 ACADM"，结论段写 "affecting CTSD protease to lyse ACADM"。全文检索"mitochond"零命中：既没有讨论 ACADM 的线粒体定位，也没有提供 CTSD 进入线粒体、或 ACADM 出现在溶酶体/内体的证据。Figure 6I 做了 CTSD 与 ACADM 的免疫荧光共定位，但没有线粒体标志物（如 TOM20、COX IV）参与，也没有溶酶体标志物的三重染色；没有标志物的"共定位"在分辨率有限的宽场荧光下很容易由胞质弥散信号造成。要支撑"降解"，最低限度需要：带线粒体标志物的共定位、线粒体组分的免疫印迹、以及体外纯化 CTSD 与 ACADM 的孵育实验。

### 同一段里，ACADM 既"不直接调控"又"抑制增殖与侵袭"

Results 一处写 "ACADM, an enzyme involved in fatty acid metabolism, does not directly regulate cellular proliferation, invasion, or metastasis"，紧接着在下一段写 "the overexpression of ACADM inhibited the proliferation and invasion of SW480 and SW620 cells"。前一句用来论证"ACADM 需要上游解释"，后一句却给出了表型。两句都出自本文，读者无法判断作者究竟认为 ACADM 能否直接影响侵袭表型。若 ACADM 本身能抑制侵袭，则 CTSD→ACADM 这条链的必要性反而更强，但作者没有顺着这个逻辑走，而是转去用 WikiPathways 富集引向铁死亡。

### 铁死亡的命名只靠三条蛋白

支撑"ACADM/ferroptosis 轴"的读数是 ACSL4、SLC7A11、GPX4 的蛋白水平变化，全部放在 Figure S3B（补充材料）。没有脂质过氧化产物（MDA、4-HNE）、没有二价铁测定、没有 ferrostatin-1 或 liproxstatin 的挽救实验、没有电镜形态。三条蛋白的变化方向也不完全自洽：文中说 ACADM 与 ACSL4 正相关、与 SLC7A11/GPX4 负相关，而 N263Q 细胞中 SLC7A11 与 GPX4 降低；按铁死亡的常规读法，SLC7A11/GPX4 下降意味着抗铁死亡能力减弱，与"N263Q 抑制转移"这一表型方向需要更细的衔接说明，文中没有。以三条蛋白给一条通路命名，属于过度标记。

### 分泌方向的结论与数据相反

Figure 4C 的结果是：N263Q 单突变体的 CTSD 分泌减少，而 N263Q/N134Q 双突变体的分泌反而增加。作者随即写 "Therefore, CRC cells could not secrete CTSD owing to the loss of N-glycosylation modification of CTSD at residue 263"。双突变体去掉了两个糖基，分泌却上升，正是对"失去 263 位糖基就不能分泌"的反例。讨论里作者其实承认了这一点（"losing N-glycan at residue 263 hindered CTSD secretion, whereas losing N-glycans at 2 sites increased its secretion"），并写"机制需进一步研究"。结果段的"could not"与讨论段的"hindered/increased"并存，属同一批数据的两种强度。

### 人的证据是表达相关，不是糖基化相关

队列侧给了三块人数据：14 对病灶的糖蛋白质组、90 例的 IHC 评分相关、TCGA 的表达与生存。第一块能说明 N263 的糖基化水平在两处病灶间不同；第二块只测 CTSD 与 ACADM 的蛋白表达，测不到糖基化；第三块只有 mRNA。也就是说，"N263 糖基化与肝转移相关"这一命题在人身上只有 14 对样本支撑，其余两块人数据说明的是 CTSD/ACADM 表达与预后相关，两者不能互相替代。摘要把三者合并成 "N-glycosylation modification at residue 263 of CTSD affects liver metastasis"，读起来像是人身上的糖基化已被验证。

### 脾内注射测的是定植，不是转移全程

在体实验用脾内注射 1×10⁶ 细胞、4 周后计数肝/肺转移灶。这一模型绕过了原发灶的局部侵袭与血管内渗，直接进入门脉循环，因此它检验的是"到达肝脏后能否定植生长"，而不是"能否从原发灶转移出去"。本文同时做了皮下成瘤（5×10⁵ 细胞），但皮下瘤只测体积，不涉及转移。标题里的 "liver metastases" 若指临床过程，脾内注射模型的支持力度有限；若指定植能力，则应在文中明确限定。

### 缺的那一个挽救实验

若 CTSD N263 糖基化的作用是"降解 ACADM 从而推动铁死亡与侵袭"，最直接的检验是在 N263Q 细胞中回补 ACADM，看侵袭与铁死亡指标是否回到 WT 水平。全文检索"rescue"零命中，说明这一实验没有做。没有它，ACADM 只是与表型同向变化的一个分子，而不是必要中介；STT3B/DDOST 敲低与 N263Q 表型"一致"（Figure S3C–E）也只是并行现象，不能证明同一条链。

DeepSeek
