# 两校名册校准（严格口径：50 人抽样 + 每校 50 例人工复核）

日期：2026-12-19。口径：拼音变体 + PubMed 作者级单位核对；单字母缩写变体标 `ambiguous`，不计入确认召回。

## 北医

| 指标 | 值 |
|---|---|
| 抽样人数 | 50 |
| 有效样本（剔除 ambiguous） | 36 |
| high（全拼+院系命中） | 34 |
| medium（全拼+学院命中） | 2 |
| low（仅缩写命中） | 0 |
| ambiguous（同校同名/单字母缩写/院系冲突） | 14 |
| 未匹配 | 0 |
| **召回率（usable/有效样本）** | **100.0%** |
| 证据条数 | 139 |

未进入可用集：吴丹、李扬、孙宏玉、江滨、叶新山、夏青、胡新、杨兴林、李莉、陈华、张力勤、刘东阳、许迎利、张亮仁

命中所用变体：full_concat 49、full_space 13、initial_2 3

## 中山医

| 指标 | 值 |
|---|---|
| 抽样人数 | 50 |
| 有效样本（剔除 ambiguous） | 43 |
| high（全拼+院系命中） | 33 |
| medium（全拼+学院命中） | 6 |
| low（仅缩写命中） | 0 |
| ambiguous（同校同名/单字母缩写/院系冲突） | 7 |
| 未匹配 | 4 |
| **召回率（usable/有效样本）** | **90.7%** |
| 证据条数 | 128 |

未进入可用集：李良、徐春亮、陈丽倩、刘超、黄玮俊、韩聪聪、徐劲、徐小云、周毅、魏望东、傅正蓉

命中所用变体：full_concat 46、full_space 9、initial_2 3

## 合计

- 抽样 100 人，可用（high+medium）75 人，整体召回 94.9%（有效样本 79）
- ambiguous 排除 21 人，不计入召回分母

## 人工复核（每校 50 例）

- 复核 100 例（北医 50、中山医 50）
- 判定：correct 51、ambiguous 正确降级 20、wrong 2、uncertain 23、漏召回 4
- **误配率（wrong / usable）**：2/75 = 2.7%

| 学校 | 姓名 | 判定 | 成因/依据 |
|---|---|---|---|
| 北医 | 朱薛辰 | correct |  |
| 北医 | 赵东宇 | correct |  |
| 北医 | 李志新 | correct |  |
| 北医 | 汪丽恒 | correct |  |
| 北医 | 钟超 | uncertain | 仅见系统生物医学单位串，科室证据在另一条 aff |
| 北医 | 向若兰 | correct |  |
| 北医 | 邹万忠 | wrong_affiliation | 证据为第一医院肾内科，未落到病理学系 |
| 北医 | 吴丹 | ambiguous_ok | 院系冲突已正确降级 |
| 北医 | 张培培 | uncertain | 作者级 aff 为空 |
| 北医 | 李扬 | ambiguous_ok | 无 aff，已降级 |
| 北医 | 陈香梅 | correct |  |
| 北医 | 王韵 | correct |  |
| 北医 | 孙宏玉 | uncertain | 护理学院未在科室词表，被误判院系冲突 |
| 北医 | 铁璐 | correct |  |
| 北医 | 江滨 | ambiguous_ok | 生化单位串，已降级 |
| 北医 | 陈宇晗 | uncertain | 仅学院级 |
| 北医 | 曾克武 | correct | 补变体后命中（姓氏 Ceng→Zeng 纠正） |
| 北医 | 李鲜婵 | correct |  |
| 北医 | 叶新山 | ambiguous_ok | 药学单位串无化学生物学，已降级 |
| 北医 | 夏青 | ambiguous_ok | 化学系单位串，已降级 |
| 北医 | 张宏权 | correct |  |
| 北医 | 胡新 | ambiguous_ok | 护理学院同名，已降级 |
| 北医 | 崔庆华 | correct |  |
| 北医 | 黄薇 | uncertain | 作者级 aff 为空 |
| 北医 | 刘利梅 | correct |  |
| 北医 | 杨兴林 | ambiguous_ok | 仅药学院级，已降级 |
| 北医 | 钟延丰 | correct |  |
| 北医 | 韩晶岩 | correct |  |
| 北医 | 李莉 | ambiguous_ok | 生理单位串，已降级 |
| 北医 | 陈华 | ambiguous_ok | 无 aff，护理同名多，已降级 |
| 北医 | 向倩 | correct | 第一医院药学部即临床药学 |
| 北医 | 陈英玉 | correct |  |
| 北医 | 郭晓宇 | correct |  |
| 北医 | 罗建沅 | correct |  |
| 北医 | 王海英 | correct |  |
| 北医 | 张力勤 | ambiguous_ok | 仅天然药物国重，已降级 |
| 北医 | 杨恩策 | uncertain | 系统生物医学/生信单位串 |
| 北医 | 岑程 | correct |  |
| 北医 | 刘东阳 | ambiguous_ok | 化学系单位串，已降级 |
| 北医 | 李默 | uncertain | 生殖中心单位串，未见解剖/组胚 |
| 北医 | 尹悦 | uncertain | 心血管/生理单位串 |
| 北医 | 万沛星 | correct | 学院级 medium |
| 北医 | 许迎利 | ambiguous_ok | 无科室证据，已降级 |
| 北医 | 汪南平 | correct |  |
| 北医 | 孟祥豹 | uncertain | 仅天然药物国重 |
| 北医 | 何冰 | correct |  |
| 北医 | 张亮仁 | ambiguous_ok | 仅天然药物国重，已降级 |
| 北医 | 曾克武 | correct | 补变体后命中（姓氏 Ceng→Zeng 纠正） |
| 北医 | 尹艳慧 | correct |  |
| 北医 | 杨玉霞 | correct |  |
| 中山医 | 秦宇欣 | correct | 学院级 medium |
| 中山医 | 罗涛 | uncertain | 肿瘤单位串，未见解剖 |
| 中山医 | 蔡俊超 | uncertain | 仅到学院 |
| 中山医 | 李淼新 | uncertain | 学院+热带病，未见信息学 |
| 中山医 | 沈佳 | correct |  |
| 中山医 | 徐小云 | missed | 未检索到 |
| 中山医 | 李良 | ambiguous_ok | 无 aff，已降级 |
| 中山医 | 曾燕妮 | correct | 补变体后命中（姓氏 Ceng→Zeng 纠正） |
| 中山医 | 向秋玲 | uncertain | 仅学院级 |
| 中山医 | 何振健 | correct | 学院级 medium |
| 中山医 | 刘水平 | uncertain | 作者级 aff 为空 |
| 中山医 | 魏超 | correct | 学院级 medium |
| 中山医 | 高国全 | correct |  |
| 中山医 | 杜艳华 | correct |  |
| 中山医 | 徐春亮 | ambiguous_ok | 干细胞实验室，科室未命中，已降级 |
| 中山医 | 钟小敏 | uncertain | Department of Biology 未命中 Cell Biology |
| 中山医 | 方珍珍 | correct | 学院级 medium |
| 中山医 | 丁涛 | correct |  |
| 中山医 | 陈丽倩 | ambiguous_ok | 生命科学学院，已降级（原误配已排除） |
| 中山医 | 魏望东 | missed | 未检索到 |
| 中山医 | 姜美花 | correct |  |
| 中山医 | 刘超 | ambiguous_ok | 无 aff，已降级 |
| 中山医 | 周毅 | missed | 未检索到 |
| 中山医 | 权力 | uncertain | 人类病毒学研究所，未见法医 |
| 中山医 | 孙希 | correct |  |
| 中山医 | 银巍 | correct |  |
| 中山医 | 孙宏钰 | correct |  |
| 中山医 | 时燕薇 | correct |  |
| 中山医 | 李勃兴 | uncertain | 神经科学项目，未见生理 |
| 中山医 | 张小敏 | uncertain | 神经科学项目，未见病理生理 |
| 中山医 | 唐秀晓 | wrong_affiliation | 第七附属医院康复医学科 |
| 中山医 | 王亚宁 | uncertain | 干细胞中心，未见组胚 |
| 中山医 | 林园 | correct |  |
| 中山医 | 黄玮俊 | ambiguous_ok | 干细胞中心，已降级 |
| 中山医 | 李永林 | uncertain | 神经科学项目，未见解剖 |
| 中山医 | 韩聪聪 | ambiguous_ok | 药理/心脑血管，科室空，已降级 |
| 中山医 | 王金凯 | correct |  |
| 中山医 | 张东京 | uncertain | 热带病实验室，未见寄生虫学 |
| 中山医 | 吕德坚 | correct |  |
| 中山医 | 张译文 | correct | 学院级 medium |
| 中山医 | 赵虎 | correct |  |
| 中山医 | 傅正蓉 | missed | 未检索到 |
| 中山医 | 徐劲 | ambiguous_ok | 无 aff，已降级 |
| 中山医 | 杨明珠 | uncertain | 干细胞中心，未见组胚 |
| 中山医 | 钱军 | correct | 学院级 medium |
| 中山医 | 周家国 | correct |  |
| 中山医 | 刘小山 | correct |  |
| 中山医 | 刘思雪 | correct |  |
| 中山医 | 黄潋滟 | uncertain | 神经科学项目，未见病理生理 |
| 中山医 | 姚成果 | correct |  |

成因分布：correct 51、uncertain 23、ambiguous_ok 20、missed 4、wrong_affiliation 2
