# ISOLATION：仓库边界规则

> 本仓库为独立私有文献研究仓，内容永不与其他仓库混同：不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用仅以只读链接/DOI 形式出现。

## 1. 与 `njmu-literature` 的隔离

- **不共享数据**：本仓的数据库、抓取结果、下载目录均独立生成，不复用对方仓的任何中间产物。
- **不复制文件**：不把对方仓的 roster、metadata、PDF、critiques、profile 拷贝进本仓。
- **不设 submodule**：两仓之间没有 git 子模块关系。
- **不共用发布流程**：各自独立提交、独立推送、独立校验，不用同一批脚本互推。
- **跨仓只读**：只允许以 DOI、公开 URL 等只读标识互相提及，不引用对方仓的内部文件路径。

## 2. 内容边界

- 只收录本项目自身生成的文件：`roster/`、`metadata/`、`papers/`、`critiques/`、`profile/`、`reports/`、`scripts/`、`snapshots/`。
- 不混入其他项目的代码、数据或配置；不放入临时文件与缓存（`.work/`、`__pycache__/`、`*.log` 已排除）。

## 3. 数据边界

- `roster/` 只含公开页面上的姓名与职务信息，不含手机号、身份证号、私人邮箱。
- `metadata/` 只含题录与匹配关系。
- `papers/oa/` 只含开放获取全文；付费墙论文只有元数据。
- `critiques/` 只含本项目独立撰写的评论文本。

## 4. 操作边界

- 不 force-push，不改写已推送历史，不建 public 镜像。
- 不使用 Git LFS（`*.pdf -filter`），PDF 以普通文件入库。
- 凭据只做命令级注入，不写入 `.git/config`、不落盘、不回显。

## 5. 校验

- 每个入库文件登记于 `PROVENANCE.csv`（sha256、字节数、来源、许可、access、redaction、批次）。
- PDF 入库前校验 `%PDF` 文件头与 SHA-256。
