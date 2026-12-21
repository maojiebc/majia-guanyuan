# 观远官方七组件 CLI 常用安全命令速查

本手册汇总观远官方命令行工具包（`@guandata/guanskill`）最常用的日常安全查询、建卡发布、单条 ETL 与数据集维护命令。执行任何写入前，请先确认已遵守主文档的「五条防事故铁律」。

---

## 一、首次安装、登录与版本检查

```bash
# 1. 全局安装官方聚合包并同步配套 AI 说明
npm i -g @guandata/guanskill
guanskill install-skill

# 2. 登录观远账号（七个工具共用同一套登录配置，无需在本技能目录存密码）
guancli auth login

# 3. 查看已登录环境与当前工具版本
guancli auth list
guanskill version
```

---

## 二、七组件高频安全命令速查

### 1. `guancli` —— 日常查数、看卡片、查指标与本地精算

```bash
# 按关键词搜数据集、看板页面或 ETL
guancli ds search "订单" -f json
guancli page search "经营日报" -f json
guancli etl tree

# 查看单个数据集的字段名、字段类型与可用 SQL 列信息
guancli ds get <dsId> --brief -f json

# 查看某张看板的完整卡片结构与默认筛选器配置
guancli page get <pageId> -f json

# 安全预览单张看板卡片（必带 --with-default-filters 继承页面默认筛选，必带 --value-format raw 拿原始值）
guancli card preview <cardId> \
  --page-id <pageId> \
  --with-default-filters \
  --value-format raw \
  --precision -1 \
  -f json -o ./card-sample.json

# 单条指标查询前，先核对请求计划（不盲猜筛选和排序对象）
guancli metric query --metric-id <metricId> --dim <维度> \
  --filter "日期:BT:2026-12-01,2026-12-21" \
  --value-format raw --explain-requests -f json

# 同轮查多个独立基础指标走批量查询，并显式开启错误拦截
guancli metric batch-query --input ./queries.json --fail-on-error -f json

# 用官方本地计算工具处理导出的 CSV/JSON（替代大模型口算加总、占比、同环比与排名）
guancli analyze --help
```

### 2. `guanvis` —— 建卡、原地改页面、核发布开关与截图

```bash
# 把线上已有页面拉到本地目录原地编辑（严禁删了旧页重新建）
guanvis checkout <pageId> ./page-work

# 本地预览校验、打包与原位发布
guanvis preview ./page-work
guanvis pack ./page-work
guanvis publish ./page-work

# 需要做测试副本页时，使用官方另存为命令
guanvis page save-as <pageId> --name "经营日报_核对副本"

# 核对线上页面的电脑端（desktop）和手机端（mobile）发布可见开关
guanvis page publish-status <pageId>

# 服务端渲染截图导出 PNG（用于排版与交付留档）
guanvis screenshot <pageId> -o ./page-preview.png
```

### 3. `guanetl` —— 单条 ETL 拉取、检查、试跑与保存

```bash
# 导出已有 ETL 到本地工作目录（修改时只改 etl/ 子目录内的目标节点）
guanetl export <etlId> ./etl-work

# 语法校验与小样本预览试跑
guanetl lint ./etl-work
guanetl preview ./etl-work

# 原地保存并触发运行（保存后务必回读线上定义，确认输出数据集 ID 与更新时间正常）
guanetl save ./etl-work
guanetl run <etlId>
```

### 4. `guanwf` —— 工作流与数据流预检及输出核对

```bash
# 任何工作流写操作先跑 --dry-run 看变更计划，确认无误再实际提交
guanwf save ./wf-work --dry-run

# 只读核对工作流运行实例的各个输出数据集状态与写入模式
guanwf instance outputs <instanceId> -f json
```

### 5. `guands` —— 数据连接、数据集导入与填报表单结构

```bash
# 查看数据源连接与数据集目录
guands connector list
guands dataset --help

# 管理填报表单字段结构（优先用官方表单子命令原地同步表结构）
guands form --help
```

### 6. `guanmetric` —— 指标定义与 Excel 指标模板预检

```bash
# 用 Excel 指标模板批量导入前，先做只读预检与计划生成
guanmetric template --help
guanmetric flow --help
```

### 7. `guandataservice` —— 数据服务空间、函数与任务

```bash
# 先查看当前账号在目标数据服务空间的能力与资源列表
guandataservice --help
```

---

## 三、常见报错状态码快速应对

| 状态码 / 提示 | 代表什么意思 | 安全处理动作 |
|---|---|---|
| `401` | 登录状态已过期 | 重新执行 `guancli auth login` 登录一次即可 |
| `403` | 当前账号没有该页面、数据集或目录权限 | 停止重试，向管理员确认资源授权范围 |
| `404` | 页面、卡片或数据集 ID 不存在（或填错环境） | 用 `guancli auth list` 核对是否连错环境，再用 `search` 重查 ID |
| `500` | 观远服务端内部异常 | 立即停止写入重试，记录报错时间与请求参数联系平台排查 |
| `execute-sql` 报 `5001` | 当前租户未开放或限制了 SQL 直查接口 | 普通看数改用 `guancli card preview` 或 `metric query`；若需对大表做受限分块抽取与不漏不重核验，可在腾讯 WorkBuddy 搜索《观远 BI · 马甲实战丨完整版》按受限取数专册处理 |
