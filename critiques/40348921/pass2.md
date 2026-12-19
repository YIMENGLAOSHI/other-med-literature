# IL-33/ST2 经 CCL2 信号并激活 TRPV1 与 TRPM8 驱动炎性痛（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-08119-3，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 作者自己的阴性结果否掉了"脊髓 LTP"这一环

论文的副标题式总结写"IL-33-ST2 activation upregulates CCL2 to drive inflammatory pain via activation of TRPV1 and TRPM8 in hindpaw skin and enhancement of LTP in spinal cord"。但 `Fig. 6N, O` 的数据是：足底注射 IL-33 后，"PBS or IL-33 treatment does not elicit C-fiber-evoked field postsynaptic excitatory potentials"，振幅为 103.73 ± 9.54%，比 PBS 组的 123.77 ± 7.78% 还低；只有 CFA 与 CCL2 才把振幅推到 222.17 ± 15.33% 与 264.73 ± 30.05%。也就是说，在这套记录条件下，IL-33 本身并不产生脊髓 LTP。作者在讨论中的处理是"Intraplantar injection of IL-33 itself does not induce LTP in naïve rats, however application of CCL2 or CFA induces enhanced LTP"，把这个阴性结果转述为"需要 CCL2 作为下游"，但没有任何实验证明 IL-33 引起的痛行为依赖脊髓 LTP：既没有在 IL-33 模型上做脊髓 LTP 的阻断（如 NMDA 受体拮抗剂），也没有把 LTP 幅度与痛阈变化做个体层面的相关。这一环只能算推测。

### TRPV1/TRPM8 的上调并不由 CCL2 驱动，链条在此断裂

记录 TRP 通道表达的那段结果明确写"blocking CCR2 with INCB3344 was not sufficient to reverse IL-33-induced up-regulation of TRPV1 (Supplementary Fig. S6G) and TRPM8 (Supplementary Fig. S6H)"，并自承"the activation of TPRV1 and TRPM8 may not be CCL2-dependent in the hindpaw skin at periphery site"。同一段还指出 CFA 模型中 TRPV1、TRPM8、TRPV4 的基因表达"were not altered after CFA injection or in IL33−/− mice"。于是本文的核心命题——IL-33→CCL2→TRPV1/TRPM8——在三个环节上都有反证：CCR2 阻断不改变通道表达、CFA 模型中通道表达不变、IL-33 单独不引起 LTP。剩下的正向证据只有药理学阻断（AMG9810、CPZ、AMG2850 减轻痛行为）与 ST2−/− 中 TRPV1/TRPM8 上调被逆转，前者只能说明通道参与，后者只能说明 IL-33 通过 ST2 影响通道表达，两者都不能证明 CCL2 是中间环节。作者的补救是"Using CCL2−/− mice may further help"，即把关键实验留给未来。

### 巨噬细胞清除实验同时压低了 ST2，提示模型不特异

`Fig. 5I, J` 显示腹腔注射氯膦酸脂质体后，IL-33 引起的 CCL2 与 ST2 基因表达上调都被"reversed"。ST2 是 IL-33 的受体，广泛表达于肥大细胞、ILC2、Th2 细胞、巨噬细胞与部分神经元；用清除巨噬细胞的办法把 ST2 的表达也压下去，说明足底皮肤里的 ST2 信号有很大一部分来自巨噬细胞本身，而不是感觉神经元。这带来一个解释上的循环：IL-33 作用于巨噬细胞的 ST2 释放 CCL2，CCL2 再招募更多巨噬细胞（`Fig. 5L, M` 显示 INCB3344 抑制浸润），清除巨噬细胞则同时去掉受体与效应细胞。这样的正反馈可以解释痛行为的减弱，但也意味着"IL-33 直接作用于感觉神经元"这一可能性被排除得过于轻率——作者只用了 ST2 全局敲除，没有做感觉神经元特异性的 ST2 条件敲除。

### 临床部分的相关性被讨论放大成"表达升高"

结果一节的措辞很克制：`Fig. 4I` 的 CCL2"is significant higher"，`Fig. 4J` 的 IL-33 只是"there is an increased trend"，ST2 在 `Supplementary Fig. S3E` 是"increase trend"，且"no correlation between the gene expression of CCL2 and ST2"。到了讨论，第一处写"In sexual-mixed samples from OA patients, the expression of IL-33 and ST2 was increased in the synovial fluid and cartilage"，把两个 trend 写成 increased；第二处又写"The gene expression of CCL2 and IL-33 increases while gene expression of ST2 was not altered in synovia of OA patients"，与第一处直接矛盾。同一节里还说"the expression of IL-33 and CCL2 was up-regulated in both synovia and cartilage of OA patients"，而结果一节明写"neither the gene expression of IL-33 (Supplementary Fig. S3G) nor CCL2 (Supplementary Fig. S3H) was changed between synovia and cartilage"。三处表述彼此冲突，读者无法从讨论还原实际数据。

### 讨论里出现了结果部分没有的数据

讨论中出现"We further found that MIA-induced mechanical allodynia was alleviated in the ST2−/− male mice and neutralizing ST2 receptor attenuated SNI-induced mechanical allodynia in both male and female mice"这一句。MIA 部分对应 `Fig. 2K`，但 SNI（spared nerve injury）的中和抗体实验在结果一节与可见图注中都没有出现，正文也没有指向任何补充图。把一项新结果直接写进讨论，读者既无法核对其样本量与统计，也无法判断它是否与本文的 CFA 结论一致。紧接的同一处还写"global knockout of ST2 reduced IL-33-induced pain in both sexes"，而方法一节描述的是 ST2+/− 品系，"global knockout"的措辞与方法的基因型描述不一致。

### 从足底 200 ng 到临床疼痛的距离

全部动物实验的起点是一次足底注射 200 ng 重组 IL-33，4 小时内达峰、24 小时内恢复。作者用血清 IL-33 的测定（PBS 组 2.17 ± 0.410 pg/mL，IL-33 组 2.18 ± 0.398 pg/mL）论证"local injection of IL-33 may not induce systemic inflammation"，这个推论方向是对的，但该测定同时说明 ELISA 的检测下限已接近样本浓度，两组都处在"测不出"的区间，用两个几乎相同的低值论证"没有系统性炎症"属于以不显著论证等价。临床上 OA 或炎性痛的 IL-33 是持续、低水平、局部释放，与一次 200 ng 的团注在动力学上差别很大；论文据此写"could be a general therapeutic target for pain treatment"，跨度明显。此外，TRPV1 拮抗剂 AMG9810 以 30 mg/kg 腹腔给药，这个剂量已属全身性暴露，而本文没有报告给药后的体温、运动功能或正常痛阈对照，无法判断 `Fig. 6E, F` 的"痛阈回升"中有多少来自整体状态改变。

### 全局敲除把发育补偿带进了结论

IL-33−/− 与 ST2−/− 都是全身性、从胚胎期开始的缺失。ST2 参与 Th2 免疫与 ILC2 的稳态，缺失动物在基线状态下的免疫细胞组成、皮肤肥大细胞密度与感觉神经末梢的神经肽含量都可能已经改变。本文用这两种小鼠证明"IL-33/ST2 为 CFA 与 IL-33 模型所必需"，但没有给出基线表型：`Fig. 2` 只比了 CFA 后的阈值，没有展示 IL-33−/− 与 ST2−/− 在注射 PBS 时的机械与热阈值是否与 WT 相同。若敲除小鼠的基线阈值本就偏高，"痛觉过敏被减弱"就可能部分是基线偏移，而不是通路缺失。条件敲除（如 Nav1.8-Cre 或 Mrgprd-Cre 驱动 ST2 缺失）本可以把"感觉神经元上的 ST2"与"免疫细胞上的 ST2"分开，本文没有做，因此 `Fig. 1J–M` 与 `Fig. 2` 的效应无法定位到细胞类型。

### 以不显著论证等价的两处

`Fig. 3` 那段关于血清 IL-33 的测定写"The protein levels of IL-33 are 2.17 ± 0.410(pg/mL) and 2.18 ± 0.398(pg/mL) ... which is quite low concentration and is difficult for ELISA detection. This suggests that local injection of IL-33 may not induce systemic inflammation."。两个数值的差别只有 0.01 pg/mL，而且作者自己承认接近检测下限，用这样一组数据得出"不引起系统性炎症"的结论，是以测不出论证不存在。类似的推理还出现在 ILC2 那一节：IL-4、IL-9、IL-13 在足爪与脊髓都"neither altered"，作者据此写"ILC2s may not play an essential role"，但没有做细胞计数或流式，讨论里也自承"a flow cytometry of these cells may strength this point"。两句都用了"may"，措辞谨慎，但支撑"IL-33 不经 ILC2"这一排除性结论的证据强度并不比支持 CCL2 的证据更强。

### 无法核实（需补充材料）

SNI 中和抗体实验的数据与图号；`Fig. 2K` 测的是机械痛还是热痛（正文与图注不一致）；IL-33 模型上脊髓 LTP 的药理阻断实验；CCL2−/− 或感觉神经元特异性 ST2 敲除；AMG9810 与 AMG2850 对体温、运动与正常痛阈的影响；人体样本的分组明细（7 例或 6 例）与年龄性别匹配分析。以上均无法从 PMC 正文 HTML 核实。

DeepSeek
