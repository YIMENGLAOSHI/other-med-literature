# 伏隔核 Tet3 缺失增强小鼠恐惧泛化与焦虑样行为（*Brain pathology*，2022）
证据基础：全文（*Brain pathology*，2022；DOI: 10.1111/bpa.13080，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **没有任何一次挽救实验，"过表达逆转"这句话在数据里找不到对应（第二遍发现，最要害）**：Fig. 8 的过表达组用的是未敲低的正常小鼠（"OE-Tet3 mice and CTR mice"），没有一组"先敲低 TET3 再回补"的动物。图题却写成"Overexpression TET3 in NAc reverses fear memory generalization and anxiety‐like behaviors"，摘要写"reverses fear memory generalization and anxiety‐like behavior in mice"。缺了回补组，两条结果只能证明 TET3 水平与表型同向变化，不能证明敲低所致表型由 TET3 缺失所中介。要把因果补齐，需要 shRNA 抗性的 Tet3 在 shTet3 背景上表达，这是本领域标准做法，本文没有做，也没有说明为何不做。

2. **"缺失"实际是 50% 的敲低，且这个 50% 由免疫荧光光密度得出；同一篇里 deficiency、absence、lack、knockdown 四个词混用（第一遍与第三遍各发现一半）**：`RESULTS` 只在一处给出幅度——"TET3 expression was reduced by 50% in the core and shell regions of NAc after 21 days of AAV injection"，依据是免疫荧光的"TET3+ cell average optical density"，不是蛋白定量，两组切片的成像参数是否一致也没有交代。而标题是 Deficiency，讨论写 the absence。残余一半表达与完全丧失之间，隔着剂量敏感性与非特异效应两种完全不同的解释，而后者所需的"手术但不注射"对照文中没有。

3. **核心指标 IBG 是 CS−/CS+ 的比值，作者把它当普通连续变量做 t 检验；而"无电击组"的比值在数学上没有定义（第一遍发现）**：`Behavior test` 定义"The index of behavioral generalization (IBG) was measured as the ratio of average freezing response of CS− to CS+ in the testing session"，此后 Fig. 1C、2C、2E、2G、2I、2M、7E、8D、8F 全部建在这个比值上。分子分母来自同一只动物的同一段测试，二者负相关；分母趋零时方差发散；而"no shock group"的 CS+ 冻结接近零，仍被算出一个 IBG 放进 Fig. 1C 当基线。比值还会把"CS− 升高"与"CS+ 下降"混成同一个方向，正文只报告了 CS− 的变化。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："在小鼠伏隔核以 AAV-shRNA 将 TET3 表达降低约 50% 后，0.4 mA 与 0.8 mA 足底电击条件下的 CS− 冻结比例与 CS−/CS+ 比值升高，旷场中央区停留减少、高架十字开臂时间减少，NAc 的树突总长度、棘密度、突触密度与 PSD 长度厚度下降，5hmC 降低、5mC 升高，突触可塑性相关基因（Homer1、Bdnf、Dlg4、Gria1 等）下调、免疫相关基因（Stat1、B2m、C3、Cd68 等）上调，Iba1 阳性细胞增多；连续三日 NAc 局部给予 CD39 抑制剂 ARL67156 可翻转上述行为与棘密度改变。作者据此提出 TET3 经突触可塑性与 CD39-微胶质通路调控恐惧泛化，但未报告挽救实验、ARL67156 剂量与选择性验证，'缺失/缺失所致'的表述应改为'部分敲低相关'。"

理由：这是一项在广度上明显超过同类的动物研究。行为（恐惧泛化、旷场、高架十字、糖水偏好、悬尾、体重）、分子（TET1/2/3、TDG 蛋白、Tet1/Tet2/Dnmt1/3a/3b 的 mRNA、5hmC 与 5mC 全局水平）、转录组（四组、每组三个重复、GO 与 KEGG）、形态（Golgi 的总长度与棘密度、电镜的突触密度与 PSD 长度厚度）、药理（去甲基化酶抑制剂、CD39 抑制剂）、以及增益方向（dSaCas9 激活内源 Tet3）六个层面互相咬合，且时间进程做到了 1、7、14 天。这样的工作量在同批 17 篇里是少见的。

作者的自我限定也比多数同类论文诚实：明确写出"One of the limitations of our study is female mice were not included"，并给出理由与后续方向；讨论里主动承认海马体外结果与本文 NAc 结果方向相反，并用 NAc 九成为 GABA 能神经元来解释，而不是回避。行为学里用糖水偏好与悬尾排除抑郁这条路径，虽然不足以排除全部一般健康状况的影响，至少说明作者意识到了混淆的方向。

真正的问题集中在三处推断跳跃。第一，把双侧操作（敲低与过表达）读成同一机制的两个方向，而两者不在同一批动物身上。第二，把 50% 的敲低称为缺失。第三，把比值型指标当正态变量检验。这三处都不需要重做全部实验即可部分修补：补一组 shTet3 + 抗性 Tet3 的回补、改用动物层面的混合模型并同时报告 CS+ 与 CS− 的绝对值、把 deficiency 改成 knockdown，结论的力度会相应下调，但可信度会明显上升。

还有两点需要给使用者标出。其一，1,5-isoquinolinediol 的给药途径在方法（"injected via an intraperitoneal pathway"）与结果（"into the NAc"）之间相反，Fig. 2K 的图注站在腹腔一侧；在这一处澄清之前，Fig. 2L、2M 不能被称为"NAc 内抑制去甲基化"的证据。其二，NAc 注射为单一位点 300 nl，扩散半径未测，"NAc"这一解剖断言实际只覆盖一个很小的柱状体积，讨论却按整个核团来谈。

**无法核实清单**

- 是否存在 shTet3 背景上的 Tet3 回补实验；
- shTet3 组残余 TET3 蛋白的绝对量；
- 两组免疫荧光切片的采集参数是否一致；
- 强应激组（1.2 mA）CS− 与 CS+ 冻结率的均值与方差（"天花板效应"是否成立）；
- 1,5-isoquinolinediol 的真实给药途径、脑内暴露与靶点抑制证据；
- ARL67156 的剂量、体积、溶剂与套管位置核查结果；
- Cd73 与 A1R 在 qPCR 中的变化方向；
- 微胶质吞噬突触的形态学或功能学证据；
- 行为学各测试人数不等（11/13、8/8、12/16）的排除规则；
- 14 天时间点由 10 只减为 8 只的原因；
- RNA-seq 的建库化学（QuantSeq 还是 poly-T 富集后片段化）、测序深度、批次结构与原始数据登记号；
- 电镜与 Golgi 统计时是否采用动物层面的混合效应模型；
- 伦理批准编号；
- 是否存在预印本、勘误或版本更新。

**最关键的三条修改建议**

1. 补一组挽救实验并改写相应措辞：在 shTet3 小鼠的 NAc 中表达 shRNA 抗性的 Tet3，检测 CS− 冻结、IBG、棘密度与 5hmC 是否回到对照水平；若无法补做，把 Fig. 8 的图题与摘要中的"reverses ... induced by stress"改为"overexpression of TET3 in naive mice reduces generalization under moderate shock"，并在讨论中明确写出缺少回补这一限制。

2. 重做 IBG 的统计：以 CS+ 与 CS− 的冻结率作为两个重复测量结局，用动物为单位的混合模型（组 × 线索 × 天数）替代对比值的 t 检验；同时逐图报告 CS+ 的组间比较，删除或单列"no shock group"的 IBG；电镜与 Golgi 数据改用"每只动物一个均值"的两水平模型，避免把五十余个突触当独立样本。

3. 补齐药物与测序两项关键参数：在方法中统一 1,5-isoquinolinediol 的给药途径（若确为腹腔，Fig. 2L、2M 的解读必须改为全身给药），给出 ARL67156 的剂量、体积与选择性验证（至少加一组 Cd39 敲低或条件性敲除）；把 RNA-seq 的建库方式、测序深度、比对流程与原始数据登记号写入数据可得性声明，替换现有的"upon reasonable request"。

DeepSeek
