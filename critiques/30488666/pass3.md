# FAM3B（PANDER）作为 FOXO1 共激活因子促进肝细胞糖异生（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14073）

## 第三遍：写作、报告规范与可复现性

### 伦理声明整篇缺失

正文从头到尾没有出现动物实验伦理审批的表述：既没有 IACUC 或实验动物福利委员会的批准文号，也没有"研究经某委员会批准"的句子。Materials and methods 只交代了动物来源（C57BL/6J、db/db 与 db/m 来自 Jackson Laboratory，8–12 周龄雄性，45% 高脂饲料 12 周造模），随后直接进入免疫组化。对 2019 年发表的动物实验论文，这是硬性缺项：读者无法确认该研究是否经过伦理审查，也无法判断动物饲养与处死方式是否合规。人体材料方面本文只用了商业 HepG2 细胞系，不涉及知情同意，但动物一端不能空缺。

### 资助与数据可得性都没有交代

全文未见致谢或资助一节（文本内检索不到基金编号与致谢段落），也未见任何数据可得性声明或补充数据清单——只有 Table S1（引物）与 Table S2（siRNA 序列）两处指向补充材料。这意味着：无法判断资助方是否参与设计；同时也无法获得 Western blot 原始图像、Co-IP 全膜、荧光定量原始数值或葡萄糖生成的标准曲线。对于以免疫印迹灰度定量为核心证据的文章，缺未裁剪原图使第三方无法核对条带归属，尤其 PANDER 存在 26 kD 与 22 kD 两种形式时，"哪一条带被定量"直接决定结论。

### 抗体与试剂的可追溯性不足

同一蛋白在三种实验里用了三种不同抗体：免疫组化用 ABclonal A1082（1:200），免疫印迹用 ABclonal A13592，免疫共沉淀用 Biosen Biotechnology 的抗 PANDER（200 μg/ml）。文中没有说明三者识别同一表位、也没有用 siRNA 敲低样本验证抗体的特异性（作者做了 PANDER 敲低实验，本可以顺带提供这张验证图）。此外，核质分离的纯度只靠 Lamin B1 与 COX4 两个标记支撑，未给交叉污染比例与回收率；免疫印迹的灰度定量统一以 β-actin 归一，但核组分样品以 β-actin 归一是否合适，文中未讨论。

### 图注与统计报告停在星号层面

所有图注的统计信息只有一句 "N = 3‐5, \*P < 0.05 vs control cells, or between two indicated groups of cells"，没有精确 P 值、没有效应量、没有置信区间、没有说明误差棒代表 SEM 还是 SD（正文统计段写 mean ± SEM，图注未重复）。qPCR 用 2⁻ΔΔCt 且仅以 β-actin 单一内参归一，没有报告扩增效率与熔解曲线；葡萄糖生成实验没有说明是比色法还是放射性法、以何种基准（每毫克蛋白、每孔细胞数、还是培养液体积）归一。这些细节缺失使"PANDER 促进糖异生"这一核心表型难以被独立复算。

### 方法大量以"如前所述"代替

方法学描述中多处写 "as detailed previously" 并指向作者自己的旧文（线粒体分离、核质分离、G6pase 启动子活性测定、PANDER 与突变体质粒的构建）。对熟悉该课题组的读者这不算障碍，但对独立复现者，关键参数（转染试剂量、荧光素酶检测时间窗、质粒用量比例）只剩文献编号。启动子区段写得具体（−1360 至 +2，含四个 FOXO1 结合位点），这是加分项；但报告基因只有 G6pase 一个，没有 PEPCK 启动子，而 PEPCK 是全文另一个被反复测量的靶基因，二者的调控是否同步因此无法从机制层面确认。

### 术语与逻辑连接词的不一致

题目与摘要用 "co-activator"（共激活因子），讨论中却同时写 "activates FOXO1 activity via a direct interaction" 与 "PANDER interacts with FOXO1 to detain it in the nucleus"。共激活因子的定义是结合在转录因子或启动子上增强转录，而"把 FOXO1 扣在核内"属于改变亚细胞定位，两者是不同层次的机制，文中没有区分哪一种在起主导作用。另有 "PANDER protein detected in the current study is a full length isoform with the molecular weight of 26 kD" 与讨论中"肥胖时核内 PANDER 增加 2–3 倍"之间缺少定量衔接——前者是定性描述，后者是定量结论。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Journal of Cellular and Molecular Medicine* 的发表版（DOI: 10.1111/jcmm.14073），含 Abstract、Introduction、Materials and methods、Results、Discussion、Conflict of interest、Author contributions 与参考文献；未见致谢、资助与数据可得性小节。评审历史、审稿人身份与轮次不在文本内，无法核实；该刊是否公开评审记录、本文是否曾以预印本发布、发表后有无更正或撤稿，同样无法从文本判断。出版年份在文本中未直接标注，本文依 DOI 推断为 2019 年。

DeepSeek
