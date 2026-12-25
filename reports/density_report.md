# 两校名册密度补充（2026-12-19）

本轮不扩院校，只把北京大学医学部、中山大学中山医学院两校的名册做密。
逐来源清册见 `roster/sources.csv`（含 `ok / empty / duplicated / skipped / render_required / unavailable` 六种状态）。

## 一、结果

| 学校 | 名册条数 | 唯一姓名 | 院系覆盖 | 教研室/科室字段 | ≥300 人 |
|---|---:|---:|---|---|---|
| 北京大学医学部 | **392** | 388 | 基础医学院 13 个系/所 + 药学院（7 学科）+ 护理学院 | 279/392（71%） | 达标 |
| 中山大学中山医学院 | **226** | 226 | 8 个学系 + 16/17 个教研室 | 教研室 167、学系 179 | 未达 300，但院系全覆盖 |

合计 618 条（原 198 条）。

## 二、北京大学医学部：基础医学院逐系补齐

系所入口来自 `https://sbms.bjmu.edu.cn/xszx/xs/index.htm`（`/jsdw/index.htm` 只是 71 字节跳转桩，指向 `lyys/index.htm`），从中拿到 17 个系/中心子站域名，再逐个找“教师队伍/科研PI/师资队伍”页。

| 系/所 | 入口 | 条数 | 说明 |
|---|---|---:|---|
| 生理学与病理生理学系 | `physiology.bjmu.edu.cn/kxyj/js/`、`kxyj/jsxx/` | 19 | 教授 15 + 副高 4 |
| 病原生物学系 | `microbiology.bjmu.edu.cn/jsdw/` | 13 | 含庄辉（院士），li 内混排日期 |
| 中西医结合教研室 | `zhongxiyi.bjmu.edu.cn/xxjs/jsdw/` | 9 | 含“新体制长聘教授”类职称 |
| 生物化学与分子生物学系 | `bcbp.bjmu.edu.cn/kxyj/kyPI/`、`fjsyjs/` | 27 | PI 15 + 副高 12 |
| 神经生物学系 | `nri.bjmu.edu.cn/jgydw/js/` | 15 | “兼职教授”页返回与教授页完全相同的 15 人，判为站点错误，整页弃用 |
| 人体解剖与组织胚胎学系 | `histo.bjmu.edu.cn/kxyj/kyPI/` | 3 | 人员构成页是图片，标 `render_required` |
| 细胞生物学系 | `medicalcellbiology.bjmu.edu.cn/kxyj/kytd/`、`jxgz/szdw/` | 10 | PI 与师资队伍去重后 10 |
| 心血管研究所 | `xxgs.bjmu.edu.cn/szll/PI/`、`szll/jsdw/` | 16 | PI 8 + 教师 8 |
| 医学遗传学系 | `medicalgenetics.bjmu.edu.cn/szdw/js/`、`fjs/` | 5 | 教授 2 + 副教授 3 |
| 免疫学系 | `immunology.bjmu.edu.cn/szdw/yjsds/` | 18 | 段落句式“姓名 北京大学基础医学院教授”，正则抽取 |
| 病理学系 | `pathology.bjmu.edu.cn/jxgz/szdw/` | 20 | — |
| 医学生物信息学系 | `biomedinfo.bjmu.edu.cn/jsdw/` | 6 | 仅姓名，无职称 |
| 药理学系 | `pharmacology.bjmu.edu.cn/kxyj/kytd/` | 6 | “导师简介 - 姓名”，含 Co-PI |
| 药学院 | `sps.bjmu.edu.cn/szdw/bssds`、`sssds`、`zzjs` | 190 | 博导 75（按 7 个学科分组）+ 硕导 37 + 在职教师其余；在职教师页未按学科分组，学科留空 |
| 护理学院 | `nursing.bjmu.edu.cn/szdw/jsmd/`（2 页） | 36 | 只有“日期 姓名”，无职称 |

未拿到名单的入口（均记入 `sources.csv`）：

- 公共卫生学院 `sph.bjmu.edu.cn` → HTTP 502，整站不可达（`unavailable`）。
- 第一/二/三临床医学院（`pkufh.com`、`pkuph.cn/mentor_list.html`、`puh3.net.cn/zhcx/zjjs.htm`）→ 服务端只返回 315/1763/1662 字符空壳，名单由前端渲染（`render_required`）。
- 口腔医学院导师页 → 新闻栏目混排，姓名散落在报道正文里，未结构化（`render_required`）。
- 基础医学院生物物理学系师资页正文为空；系统生物医学研究所 `isb.pku.edu.cn` 502；放射医学系入口只是单篇介绍文章。

## 三、中山大学中山医学院：教研室归属

`zssom.sysu.edu.cn/faculty` 单页含 4 个筛选标签（按职称/按姓名/按学系/按教研室），每个标签各挂一份卡片副本。卡片 class 自带 `filterNNN`，与筛选控件的 `data-filter` 一一对应，因此可以**不执行 JS** 直接反查归属：

- 学系 8 个（filter254–261）：病原生物学与生物安全、组织胚胎与细胞生物学、人体解剖与生理学、药理与病理生理学、免疫与微生物学、生物化学与分子生物学、遗传与生物医学信息学、法医学。
- 教研室 17 个（filter63/155/156/236/238/241–251/264）：生物安全学教研室无卡片，其余 16 个有名单。

结果：226 人，其中教研室 167 人、学系 179 人；59 人两字段皆空（专职研究人员 44 人 + 未挂教研室者），`notes` 已注明“页面未给出教研室”。

附属医院临床教师入口全部为 JS 壳，服务端正文长度：一院 132、二院 107、三院 2782、眼科中心 3023、肿瘤防治中心 99 字符，均无姓名职称，统一标 `render_required`。

## 四、抽取规则（可复现）

`scripts/harvest_bjmu.py` 用 7 类规则覆盖不同模板，`scripts/harvest_zssom.py` 用 filter 映射：

| 规则 | 适用页面 | 判定 |
|---|---|---|
| `cards` | 多数系页 `<li>` 卡片 | `li` 文本切“姓名 + 职称”，姓名首字须为常见姓氏，余下须以职称词开头（2/3/4 字依次尝试） |
| `title_cls` | gpArticleTitle 模板（心血管所 PI） | `.gpArticleTitle` 取姓名，父链接剩余文本取职称 |
| `repeat` | 姓名重复 + 简介（心血管所教师） | `^姓名\s+同名` |
| `sections` | 药学院按学科分组 | `div.dWrap_title02>h3` 定学科，`div.dList02 a` 取姓名 |
| `table` | 静态表格 | 行内前两列匹配“2–4 汉字 + 职称” |
| `para` | 免疫学系 | 正文 `姓名 北京大学基础医学院(教授\|研究员\|副教授\|副研究员)` |
| `pi` | 药理系团队页 | `导师简介 - 姓名`，`&` 分隔多人 |
| `dated` | 护理学院、病原系 | 前缀日期后取姓名 |
| `names` | 生物信息学系 | 仅取 2–4 字纯汉字链接 |

合并口径见 `scripts/build_roster.py`：同机构同名归并、教研室/学系互补、跨院系同名保留两行并标“跨院系兼任（同校多单位同名）”——本轮共 4 例（曾克武、姜长涛、罗建沅、郑杰），属真实双聘或同名待核，未强行合并。
