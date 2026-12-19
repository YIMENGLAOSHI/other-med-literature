# 锁定T形钢板内侧开放楔形胫骨高位截骨术后手术部位感染的发生率与危险因素（*International Wound Journal*，2023）
证据基础：全文（*International Wound Journal*，2023；DOI: 10.1111/iwj.14124，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 纳入时间窗在摘要与方法里是两个区间

摘要写"This retrospective study included consecutive patients who underwent MOWHTO... in two tertiary referral hospitals from January 2019 and June 2021"，`METHODS` 一节的`Data resource and inclusion and exclusion criteria`则写"between January 2018 and July 2021"。两个区间的起点差一年、终点差一个月。对一项以发生率为主要结果的回顾性队列，观察窗直接决定人年数与事件数；两种写法对应两套分母。这不是排版笔误可以解释的差异，因为摘要与正文分别是读者判断"这 30 例 SSI 是几年内积累的"的唯一依据，而 4.2% 这个比例不会因为窗口变化而变，绝对风险却会。

### 分母是膝关节，分析单位是患者，两者从未对齐

`RESULTS` 开头写"There were 616 patients with 708 procedures (92 patients with bilateral procedures)"，SSI 为"30 operated knees in 30 patients"，发生率"4.2% (30/708)"。但 Table 1 的两列是"616 例中的 586 例无 SSI"与"30 例 SSI"，即患者层面；进制变量也全部是患者属性。于是同一篇文章里，发生率的单位是膝，危险因素的单位是人，而 92 例双侧患者的两条腿并不独立——同一患者的双侧截骨共享体质、术者、围手术期管理与随访渠道。把 708 当分母算率、把 616 当分母做回归，既没有聚类稳健方差，也没有把双侧患者单列，读者无法判断 30 例 SSI 中有几例来自双侧患者。

### 表 1 的列标题把两组对调了

Table 1 的表头写作"Variables SSI group (n = 586) Non‐SSI group (n = 30)"。586 是 616 减 30 的结果，显然是未感染组；30 才是 SSI 组。列标题互换之后，表内所有百分比的方向都反了：例如"Diabetes mellitus 65 (11.1) 8 (26.7) .010"，若按表头读，就是 SSI 组糖尿病占 11.1%、非 SSI 组占 26.7%，与正文"comorbid diabetes (26.7% vs 11.1%, P = .010)"的方向正好相反。这类错误会让只读表格的读者得出与作者相反的结论，而正文没有一处提示表头有误。

### 肥胖这一行有三套互不相容的数

摘要与 `RESULTS` 一节都写"morbidity obesity (≥32 kg/m2) (20.0% vs 8.9%, P = .042)"；Table 1 的同一行写"56 (21.5) 6 (26.7) .504"。三处不一致：按 30 例 SSI 计，6 例应为 20.0%，表里却是 26.7%（即 8 例）；按 586 例非 SSI 计，56 例应为 9.6%，表里却是 21.5%。P 值也分两套（.042 与 .504），一个把肥胖列为单因素显著、一个列为不显著。由于肥胖在摘要里被当作"单因素分析显示有差异"的代表性变量，这一行的混乱直接影响到"哪些变量进入多因素模型"的可追溯性。

### 30 例事件、7 个候选变量与逐步法

`Statistical analysis` 一节写"Multivariate logistic regression analysis using the stepwise backward method was performed, with variables tested with P < .10 in the univariate analyses entered"。按正文列举，进入候选的至少有 morbid obesity、diabetes、active smoking、time from admission to operation、type of bone grafting、lymphocyte count、size of osteotomy ≥12 mm 共 7 项，最终保留 3 项。以 30 例事件计，事件-变量比约 4:1，仍低于常用的 10:1；而逐步法在这么小的样本里会系统性放大被选中变量的 OR、压窄其置信区间。Table 2 里 allogeneic/artificial 骨移植的 OR 2.4（95% CI 1.0–10.8）就是这种状态的直接体现：下限四舍五入后等于 1，上限是下限的十倍。

### 拟合优度的判定标准写反了

方法写"Hosmer–Lemeshow test and the adjusted Nagelkerke R 2 value were used to evaluate the goodness‐of‐fit of the final model, with P > .05 and R 2 value of <.750 representing an acceptable fitting"。Nagelkerke R² 越高表示解释力越强，把"小于 .750"当作可接受门槛，等于说解释力越低越好；而结果报告的是"adjusted Nagelkerke R 2 = .413"，恰好落在这一倒置标准之内。换句话说，作者用一条写反的规则为自己的模型背书。同一段还把置信区间写成"95% confidential interval"，缩写表里同样写"CI confidential interval"。

### 术者与中心两个层级被压平成一行数字

`RESULTS` 开头写"Twenty‐seven orthopaedic surgeons performed all the procedures, with an average of 26.2 (range, 2‐97) for one surgeon"。27 名术者、人均 26 台、最少 2 台、最多 97 台，意味着术者之间的手术量相差近 50 倍。截骨间隙的大小、是否植骨、引流管是否放置（`MOWHTO procedure and postoperative management` 写"At the discretion of the treating surgeon, a drainage tube was applied"）、切口缝合方式，都由术者决定；这些决定与 SSI 直接相关。把 708 个膝关节当作 708 个独立观测，等于假定术者之间没有差异，而文章又没有做术者层面的聚类或分层。

中心层面同样被压平：两家医院（The First 与 The Third Hospital of Hebei Medical University）的病例被合并成一个 616 例的队列，全文没有给出两家医院各自的例数与 SSI 数。若两院的 SSI 率相差一个数量级，合并后的 4.2% 就没有任何一家医院能对应。

### 引流管由术者决定，却没有进入任何模型

`MOWHTO procedure and postoperative management` 写"At the discretion of the treating surgeon, a drainage tube was applied and typically removed on the postoperative day 2"。引流管与切口渗液、逆行感染的关系在骨科文献里长期有争议，把它作为"由术者决定"的变量记录下来，却在单因素与多因素分析中完全不见，等于承认存在一个未测量的术者层面变量。同一段还写"Prophylactic antibiotics with 1 g of cefazolin Q8H for 1 day was administered in all patients"，而前文又说术前单剂"administered 30 min prior to skin incision or tourniquet inflation"；术后 1 天 Q8H 的延续用药与当前提倡的单剂或 24 小时内停药的指南方向相反，文中既未讨论也未作为变量。

### 无法核实（需补充材料）

摘要与正文两个时间窗中哪一个为真；92 例双侧患者中 SSI 是单侧还是双侧、共涉及几个膝关节；27 名术者各自的手术量与 SSI 分布；Table 1 肥胖行究竟对应 6 例还是 8 例 SSI；进入多因素模型的完整候选变量清单与逐步法每一步的剔除记录；骨移植三分类的整体检验 P 值；术者层面的聚类是否处理；失访人数；引流管使用比例（文中写"At the discretion of the treating surgeon"）——正文与可获取表格均未提供，本批判无法核实。

DeepSeek
