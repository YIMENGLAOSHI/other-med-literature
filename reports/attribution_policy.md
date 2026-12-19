# 论文归属层级政策（attribution_level）

## 为什么要有这一层
医学院校作者的 affiliation 常常只写到校名或医院名，学科/教研室很少出现。把这类命中硬判成
“院系级一致”，会导致个人层面的论文归属失真。因此新增 `attribution_level`：

| 值 | 判定依据 | 允许用途 |
|---|---|---|
| `department` | 作者 affiliation 命中院系/教研室/学科词 | 可用于**个人画像** |
| `hospital` | 只命中具体附属医院/教学医院名 | 仅用于**医院层面统计** |
| `school` | 只命中校名或学校统称 | 仅用于**全校统计**，**不得**用于任何个人论文归属展示 |

## 个人画像的额外标记
`medium` 且只能判到 `school` 的记录，在个人画像中一律标 `attribution_insufficient`，
不展示其论文清单，只计入全校/医院口径统计。

## 河北医科现状（50 例抽样）
| attribution_level | 条数 |
|---|---:|
| hospital | 32 |
| school | 18 |
| department | 0 |

该校高、中置信命中全部落在 hospital/school 级，故**不具备个人画像条件**，只能用于医院/全校统计。
