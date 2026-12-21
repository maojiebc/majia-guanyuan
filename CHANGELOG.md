# Changelog

## V3.6.0（2026-12-22）分块取数前预检

- 新增只读本机预检，检查计划、串行锁、未确认请求、可用空间、账本和已完成文件。损坏或缺少必需信息时提示待核，保留原文件。
- 在经批准的独立测试环境执行一次小范围只读预览，核对返回行数及落盘文件哈希。工具仍需要独立核对服务端运行状态。

## V3.5.7（2026-12-22）数据服务入口与工作流预览

- 对齐官方聚合包 0.1.65、CLI 1.0.81 和工作流 0.1.849。将独立数据服务 CLI 纳入精确依赖检查。
- 明确工作流返回行数、展示行数和完整性的区别，补充草稿目录及过期编译结果的处理。合成工作流验证目录随本地导出保留。
- 用公开 Git 分支引用核对附属项目完整提交，修复 GitHub REST 限流导致的周检失败。附属项目提交未变。

## V3.5.6（2026-12-14）指标联合查询与输出核对

- 对齐官方聚合包 0.1.63 和 CLI 1.0.80。联合指标查询先核主题、粒度与服务端能力。多条件 OR 无法完整执行时明确保留失败。
- 卡片用实际生效的两端日期对账，计算保留原始数值。离线复跑分析计划，确认近似小数与完整结果文件的精确分数如何使用。
- 补充工作流实例输出、复杂报表导入、ETL 保存、表单行数和指标模板的核对规则。附属项目提交未变。

## V3.5.5（2026-12-07）看板日期与工作流保存兼容

- 对齐官方聚合包 0.1.62、CLI 1.0.79 和 guanwf 0.1.847。
- 说明如何核对看板日期范围两端及复现浏览器临时区间。合成示例验证仅修改结束日期时对账范围会变化。
- 补充工作流 SQL 排版、首次保存中断后的回读规则和网关兼容说明。附属项目提交未变。

## V3.5.4（2026-11-30）分析交付、SQL 字段与发布状态

- 对齐官方聚合包 0.1.60 和 CLI 1.0.77。分析回执按版本读取，完整结果取自 resultFile，保留精确分数。
- SQL 查询先核对表名、可用列和类型；数据落盘仍需验范围与行数。明确空指标卡结果、指标目标、页面发布开关与实际可见性的验收边界。
- 工作流同名输出、字段类型和文件数据替换按官方预检结果处理。复跑现有合成流水线，附属项目提交未变。

## V3.5.3（2026-11-23）指标排序和页面兼容

- 对齐官方聚合包 0.1.56 和 CLI 1.0.73。指标与维度同名时先核排序对象，读取加速配置被拒绝时保留指标详情。
- 嵌套标签页按原层级、筛选位置和有效默认值验收。补充 SQL 节点别名、工作流保存冲突和原子指标预检的版本边界。
- 用官方发布包、隔离安装和命令帮助核验。附属项目提交未变。

## V3.5.2（2026-11-11）官方连续计算与取数兼容

- 对齐guanskill0.1.55 / CLI1.0.72 / guanvis0.1.62 / guands0.1.41；六组件精确依赖已对齐，附属4.12.1提交未变。
- 连续计算路由官方pipeline，区分精确analysis-pipeline/v1和旧analysis/v1，明确完整输入、候选范围、NULL、结果路径与展示精度边界；新增可直接运行的合成计划，不实现另一套计算器。
- 补自助取数后端字段集合/追问语义、公共维度明确选择、指标快照merge/refresh/force及只读漂移检查边界；保留Tab筛选器组，MongoDB走官方专用入口。PAT/生产写入不因命令新增自动获得授权。
- 实际离线运算得到精确1/3，触及上限输入和覆盖已有目录均被拒绝；没有生产BI请求或业务验收。消费Cindy检测与兼容发布分别验收，过期续做只进行一次有界恢复。

## V3.5.1（2026-11-02）每周兼容修正与参数变化检测

- 修复看板快照遗漏数据集层 dynamicParameters：保留声明与默认值，变化指纹触发重新复查；仍排除刷新时间、行数和版本等运行信息。旧参数化快照应重新采集。
- 检查器输出 reviewPlan，区分聚合固定安装组合与额外组件审阅；已审阅的聚合滞后不再每周冒充新更新，固定依赖变化仍重新审阅。失败仍为 check_failed，不写基线。
- 审阅官方 guanskill 0.1.52 与 CLI 1.0.69—1.0.70：指标只读查询、单卡复制、ETL 发布计划与取消边界、数据集导出/模式切换、页面原地编辑和指标 DSL。补充规则与官方路由，不执行生产读写或权限、模式、调度变更。
- 本机聚合固定 CLI 1.0.69，CLI 1.0.70 仅隔离安装核对帮助；七个官方 Skill 的183个源文件逐一一致。新增离线卡片复制计划核验，无真实复制。
- 附属项目审阅至4.12.1，吸收参数上下文、未知公式不猜可加、权限面区分和产物验收纪律；不移植洞察Agent诊断/重建/向导，不继承上游测试结论，保留原实现参考及 MIT。
- 每周补丁、三周能力迭代和各渠道状态分开推进；聚合滞后、大功能或无关PR不再阻断独立兼容修正。完整边界见官方兼容说明。

## V3.5.0（2026-10-13）取数完成后的独立验收

- 新增本地 extraction_evidence.py：核对计划指纹、每前缀日期覆盖与互斥、逐行范围和基础筛选、字段一致性、哈希/行数与来源版本。无 BI 请求、不改账本、不清锁、不补取。
- 验收报告和数字出处包含来源、期间、筛选、块与行数及文件证据；显式选择的加总以本地十进制计算，空值另计、重复行保留，业务可相加性和单位另行确认。
- 两次独立测试环境预览，一行与一个空块通过；本地漏块和范围外日期错误控制均拒绝。未连接生产，未 save/run/schedule。
- 对齐官方 guanskill 0.1.46 / CLI 1.0.66 / vis 0.1.55 / etl 0.1.41 / wf 0.1.839：官方 analyze report 的完整候选池声明、参数改名分阶段保护、多键 JOIN 与输入预览范围边界。修复本项目显式 profile 被外部 OAuth2 环境重定向的风险。
- 审阅附属项目4.8.3—4.8.5，吸收4.8.4的出处范围与口径纪律；工作台和首次开场白不移植，原实现来源与 MIT 原文保留。每周兼容检查、每三周一轮能力迭代，实际改动才发版。
- 95项合成回归通过，新增完整离线验收示例；官方七个 Skill 的153个随包文件与本机内容一致。来源观察一致不代表冻结快照，业务验收仍为 false。


All notable changes to **majia-guanyuan** are recorded here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
project follows [Semantic Versioning](https://semver.org/) — see SKILL.md for
the project's specific patch / minor / major rules.

## [3.4.1] - 2026-10-12

### Changed
- 对齐 guanskill 0.1.44：guancli 1.0.65、guanvis 0.1.53、guanetl 0.1.40、guands 0.1.37、guanwf 0.1.838、guanmetric 0.1.21。
- SQL typed输出与精度消费、Gateway外部写入边界、表单子行分页完整性、ETL保存结果/新鲜版本、旧日期筛选器和物理字段保全规则；不机械改号或混装。
- 追加审阅 guanbi-agent-builder v4.8.2，保留原v4.8.1实现来源/MIT，吸收行数上限与分批成本纪律；到达上限仍保守判断可能截断。
- 每周只读检查覆盖官方npm和附属项目完整提交，独立记录审阅基线；同版本新提交也触发审阅，失败不当无更新。
- 补充六处已人工核验的普通技术措辞审计例外，保持按具体词组而非整行放行。

### Verification and scope
- 本机CLI及七个官方Skill逐文件一致，相关命令帮助已核对；只使用合成测试和离线示例，没有生产BI请求，未执行Gateway调用或任何保存/运行。
- 本版本保留v3.4.0的临时ETL终端文本限制，不因SQL支持typed而宣称ETL结果有原始类型保证。

## [3.4.0] - 2026-10-12

### Added
- 受限环境取数速查：集中 14 类接口、预览、权限、完整性与历史范围问题；补充官方只读查询何时回到本 Skill。
- `etl_preview_aggregate.py`：只调用官方 edit/export/preview、ds get/preview，批准沙箱或未持久化种子工作区；输出终端文本结果、来源/SQL 哈希、时间、版本、校准与结果哈希。脚本无 create/save/run/schedule 能力。
- `bounded_extract.py`：单并发、5 秒开始间隔、60000 行上限、日期二分、JSONL 读回与账本；慢请求暂停、超时未知状态持有、人工终态证据后缩小范围恢复。所有原始行保留，空结果不补零。
- 标准库回归、离线示例和 Skill 相对链接/路由检查。

### Changed
- 档案显式标记累计、变化率/占比、排名和去重计数不能相加；普通 SUM/COUNT 在粒度未确认时仍为 unknown。
- 主文约 80KB 下沉到约 36KB；Part 选择表保留，历史原文另存并调整相对链接。本 Skill 的分工行不再写死过期版本。
- 发现 --raw 跳过显示列投影，分块脚本改为校验后本地投影，避免宣称它降低服务端扫描量。

### Verification and scope
- 测试环境完成一次小数据集汇总及 COUNT/rowCount 校准、一条明确日期/记录范围的分块读取与完成块续跑；没有向生产 BI 发请求。
- 用户单独授权申请测试沙箱 ID；未保存、未物化输出、未触发 ETL 正式运行或改调度。SQL 预览结果保持 terminal-text，原始数值精度/类型不自动保证；累计原生与历史 TABLE_CALC 结构分别核对。
- 拆分、超时、慢请求、未知状态恢复与哈希损坏用合成测试，不宣称制造真实服务端超时或验证所有 BI 版本。
- 官方 CLI 基线和兼容版本表不变，本轮不混装独立新组件。

## [Unreleased]

## [3.3.0] — 2026-09-30

### Added

- 本地看板口径档案、所选卡片原始取数、逐格断言与定义变化检测：`scripts/dashboard_evidence.py` 的 snapshot/sample/verify/diff。仅调用官方 `page get` 与 `card preview`，认证使用明确的既有 profile。
- 原始值、明确文件路径、页面默认筛选及实际解析日志；保留别名、去重聚合、高级计算、隐藏时间宏与选择器级联。失败、空值、缺文件、疑似截断及定义漂移不能通过验收。
- 按具体数据行、输出字段、取数范围和显式容差对账；CUSTOM 前端保留定义待人工核对，不当作空成功。合成离线示例、回归测试及 GitHub Actions。
- 按需加载的操作说明与脱敏验证记录。感谢 JeremyWXL/guanbi-agent-builder 提供看板学习、档案及回归验收思路，记录固定参考版本、重新实现范围，保留上游 MIT 原文。

### Changed

- Skill 路由、双语 README、版本与隐藏 Marketplace 元数据、架构图、安装文件清单增加新能力。官方兼容基线保持 guanskill 0.1.41 / guancli 1.0.63。

### Verification and scope

- 两张真实看板只读提取 34 张卡片定义，9 张所选数据卡取数成功；16 项独立参照断言通过，5 项故意错配被拒绝；CUSTOM 与行数上限控制被拦住。业务确认仍为 draft。
- 标准库回归、合成示例与发布脱敏检查；原始配置、门店、生产数值及日志只留本地。
- 不新建或删改正式 BI 资源；没有验证前端渲染、任意自然语言问题、上游 ETL、指标平台或 SQL 直查。此次发布范围为 GitHub。

## [3.2.3] — 2026-09-28

### Changed

- 对齐 guanskill 0.1.41：guancli 1.0.63、guanvis 0.1.50、guanetl 0.1.38、guanmetric 0.1.19；guanwf 0.1.836 与 guands 0.1.35 不变。
- 单条指标查询先检查 `--explain-requests -f json` 请求计划，说明与 dry-run、raw、批量查询的区别及筛选/排序/高级计算组合边界。
- 标准模板创建指标路由官方 Flow，保留状态、逐项回读；结果未知先 reconcile，审批后 verify，不盲目重复创建。编辑使用对应类型专用命令，保留取数字段。
- 补充 ETL 输入按数据集实际类型导出/校验，以及页面 init 默认保留已有 schema.js 的行为。
- 刷新兼容基线、双语 README 最近三版、Skill 路由、隐藏 Marketplace 元数据和架构图；保留 3.2.2 已提交的脱敏案例更新。

### Verification and scope

- 核对 npm、官方 CHANGELOG 与 Skill、相关命令帮助；七个官方 Skill 逐文件一致性；本地 schema.js 保留检查；格式、版本与严格安全审计。
- 没有执行生产 BI 取数、创建、编辑或调度。Flow 说明来自官方契约，不等同本租户验证；各商店提交与公开状态分别回读。

## [3.2.2] — 2026-09-23

### Changed

- 同步当前移动看板前端：门店名称旁的编号标签、按编号筛选顾客、90天观察期保护、堂食跨日复购率与同店型前25%门槛，统一百分比展示。
- 更新合成门店数据、离线HTML和SQL参考，28个步骤仍输出19个前端视图；生产重开店特例替换为明确的合成占位。
- 补充跨POS门店维表重复导致订单金额翻倍的定位、JOIN前去重及上下游验证方法。

### Verification and scope

- 离线构建、券金额边界与顾客归属/复购条件检查；移动浏览器换店验证。
- GitHub只同步脱敏示例和参考文档，不包含生产导出、数据样本、账号或线上截图；公共SQL未在新租户执行。不发布npm或技能商店版本。

## [3.2.1] — 2026-09-20

### Changed

- 对齐官方 guanskill 0.1.39：guancli 1.0.62、guanvis 0.1.49、guanetl 0.1.37、guanwf 0.1.836、guands 0.1.35、guanmetric 0.1.18。
- 指标批量处理补充 `--fail-on-error` 与 `valueFormat: "both"`，明确计算值和展示值的用途；未知筛选/排序字段报错后修正字段，不删条件。
- 补充下游存在性检查的数量与错误边界、SQL 文件输出、内部 OAuth2 认证、BI >= 8.3.2 的 settings 覆盖条件与按平台安装。
- 修正工作流调度兼容参数与 Python 镜像版本解析说明；增加机器可读的官方版本审阅记录，供定时检查使用。
- 刷新双语 README、Skill 路由、版本元数据及架构图；旧案例与历史版本记录保留。

### Verification and scope

- npm 发布信息、官方随包变更记录、命令帮助与七个官方 Skill 内容一致性检查；Skill 格式、安全及版本审计。
- 未重跑生产 BI 查询、写入或调度；商店接收、审核通过和本机同步分别核验。

## [3.2.0] — 2026-09-15

### Added

- 手机成绩单 V2 离线示例：三个合成门店，分公司→门店筛选，按固定近7天总营业额排序，正常／异常／无核销场景。
- 26个 Spark SQL 参考步骤、19个专供输出依赖，70天无营业额也无订单的门店剔除，窗口会员去重和会员跨店比较。
- 不依赖大模型的会员集中高额订单与汤底覆盖警示、红色主标题，以及独立去重的券转化明细。
- 核销未匹配订单的分层排查说明：先追上游流水和实际券号，不用相近时间补算营收。

### Changed

- 移动端字号、间距与日期标签统一；每日明细支持总额／堂食／外卖及冻结表头，券转化支持贡献／折扣两个切片。
- 昨日／近7天／近30天／本月同步更新两个明细入口及标题，补充业务分析用途页脚。
- V1 归档保留，README 双语、Skill 入口、架构图及包文件清单指向 V2。官方CLI兼容版本保持不变。

### Verification and scope

- 固定种子离线构建；转化去重、金额未知、折扣加权与异常边界检查；390px浏览器交互验证。
- 本次只发布脱敏源码、合成数据及SQL参考，不发布生产资源、查询样本、线上截图或租户配置，不更新线上BI页面或外部技能商店。
- 离线验证不等同真实数据库SQL运行、自然调度成功或加载提速实测。

## [3.1.12] — 2026-09-14

> 内容 patch：把「加盟店老板每天打开的门店手机成绩单」沉淀成可复用经验 + 脱敏离线样本。不改官方全家桶版本 pin。

### Added

- `references/part-c-store-mobile-scorecard.md`：产品规则、20 视图契约、列名识别 vs `linkTo` 下标、换店 AND 滤空、对比块禁止家数、消费会员窗口去重、会员对照与券核销为一级模块、对照卡人均贡献为主（客单价只做右侧备注）、`pack` → `phoneLayout` → 覆盖发布、验收与脱敏表。
- `examples/store-mobile-scorecard/`：单文件离线 HTML，虚构两店，所有点击交互仍有数；`build.mjs` 按生产运行时顺序打乱视图，逼 `detectV` 按列名工作。

### Changed

- Part 选择 / C-12 / References / README 双语增加本案例入口。
- `package.json` `files` 纳入该样本；`.npmignore` 不再整目录排除 `examples/`（仍排除旧 workshop513 快照）。

### Verification

- `node examples/store-mobile-scorecard/build.mjs`：20 视图列名识别齐全；昨天合计 ≠ 近 7 天日均；两店数字不同；会员频次高于非会员。
- 公开文件扫描无真实品牌 / 门店 / 资源 ID / 生产金额。未重新发布任何线上页面。

## [3.1.11] — 2026-09-14

> 官方对齐 patch：guanskill 0.1.29 → 0.1.35。修正指标结果消费、批量状态及已失效命令，保留历史实证与实际验证边界。

### Changed

- 六组件对齐：guancli 1.0.58 / guanvis 0.1.47 / guanetl 0.1.34 / guanwf 0.1.833 / guands 0.1.32 / guanmetric 0.1.15。
- guancli：指标 batch-query、本地 analyze、统一指标 JSON、默认数值格式、页面运行态筛选，以及 SuperApp skip-build/线上 settings 保护；明确查询批次退出 0 仍可能部分失败。
- guanvis：高级筛选器、卡片池、跨视图交叉表 filterBy 校验、表格字号/网格线、原生平台安装包与覆盖发布草稿重置；保留备份和浏览/编辑两态验收。
- guanetl / guands：移除全局 task，按资源 ID 跟踪；新资源先核对落位。补充 ETL 空目录删除、历史节点 ID 导出、类型化 DSL、数据追加/替换的 --yes，以及 GUAN_FORM 结构原地同步。
- guanwf：Python 运行环境/内存预检、输出绑定和首次 CREATE_NEW 后的发布保存要求；验证只在已有草稿执行，写入确认、并发保护和逐项输出验收保留。
- guanmetric：批量上下线及逐项失败/blocked/审批状态、业务字典、模板 check-only、复合指标上游类型保护。
- 路由表改为当前能力与关键边界，逐版历史保留 CHANGELOG；新增官方兼容说明。Part E 普通表单建改转官方 guands，纠正 app 缺少 list 的旧描述；Part D 补草稿重置适用边界。
- 更新 SOP 同时核对 CLI 与已安装 Skill 内容，修复“CLI 已最新便跳过文档”的缺口；本机七个官方 Skill 重新安装并与随包内容核对。
- README 双语、版本元数据、入口说明和架构图刷新，最近记录仅保留三版。

### Verification

- npm latest、聚合包精确依赖、本机命令版本与随包文档分别核对；关键命令帮助及本地合成数据验证，详见 references/official-cli-compatibility.md。
- 本次没有重跑线上 BI 业务或写入生产资源；历史案例不升级为新版实证。安装名称、商店历史 slug 与脚本接口不变。
- GitHub 为代码发布真源；ClawHub / SkillHub 沿用 guanyuan-majia，npm 未请求。

## [3.1.10] — 2026-08-25

> 官方全家桶对齐 patch：`guanskill` 0.1.26→**0.1.29**，核心是 `guancli` **1.0.53** 的企业 OIDC、安全凭据、SuperApp 整包下载与多行 SQL 输入，以及 `guanvis` **0.1.41** 的页面/目录原地管理。无本 skill 自身护城河逻辑变更，既有写入与删除安全闸保持不变。

### Changed

- 官方六组件 pin 刷新：`guancli` **1.0.53** / `guanvis` **0.1.41** / `guanetl` **0.1.29** / `guanwf` **0.1.828** / `guands` **0.1.28** / `guanmetric` **0.1.10**。
  - **`guancli` 1.0.51 → 1.0.53**：资源全局搜索与 URL 获取；指标详情、表单筛选与字段歧义修复；企业 OIDC 与安全凭据管理；SuperApp 列表/整包下载；`ds execute-sql` 支持从文件或标准输入读取多行 SQL；下载改为原子写入并保留完整服务端错误；自动关联卡片继承筛选条件。
  - **`guanvis` 0.1.38 → 0.1.41**：附加卡片计算字段序列化修复；自定义图表最小 SDK 与视觉验收说明；页面目录及页面本身支持创建、改名、移动、删除；`publish` 可指定目标目录并拒绝残留生成器占位符；修复卡片/筛选器自有计算字段绑定误判；自动关联卡片继承筛选；支持企业 OIDC。
  - **`guanetl` 0.1.27 → 0.1.29**：改进 Skill 自动安装反馈、确认交互和 Windows 兼容性；ETL 调度保存适配会拦截原生 PUT 的客户网络代理；支持企业 OIDC 认证上下文。
  - **`guanwf` 0.1.826 → 0.1.828**：Skill 自动安装反馈与跨平台兼容；企业 OIDC 认证上下文。`--confirm` 写入门禁不变。
  - **`guands` 0.1.26 → 0.1.28**：派生字段场景 CSV 追加/替换 Schema 修复；新增 `calc-field apply` 以期望态协调新增、更新和保留计算字段；完善数据集目录创建/改名/删除；受限代理下保留后端错误；部分或全部建集失败返回非零。
  - **`guanmetric` 0.1.8 → 0.1.10**：Skill 自动安装与跨平台兼容；企业 OIDC 认证上下文。
- 路由表、Part B 当前兼容基线、Part D `guanvis` 公网版本引用、README 双语版本记录、manifest/package/marketplace、AGENTS 与架构图统一刷新到本版。
- 架构图六组件卡刷新为 **1.0.53 / 0.1.41 / 0.1.29 / 0.1.828 / 0.1.28 / 0.1.10**；标题、本 skill 徽章和日期刷新为 **v3.1.10 / 2026-08-25**。
- 本机全局树已验证只有 `@guandata/guanskill@0.1.29` 一个顶层条目，六个 bin 逐个回读均与上述版本一致；`guanskill install-skill` 已刷新官方 AI skills。PromptScript 不支持全局安装的提示为官方 installer 已知兼容性噪声，不影响已成功安装的 Codex/Claude/CodeBuddy/WorkBuddy 等目标。

### Notes

- 本次仍是“官方对齐 = patch”。页面/目录删除能力属于官方 `guanvis` / `guands` 新命令，不改变本 skill 的删除授权：任何不可逆删除仍须明确目标、确认影响并回读结果。
- npm 不属于本次公开分发范围；公开代码真源仍是 GitHub，SkillHub 与 ClawHub沿历史 `guanyuan-majia` 条目独立同步。

## [3.1.9] — 2026-08-19

> 官方全家桶 **07-24 以来 9 个聚合包版本一次性对齐** patch —— `guanskill` 0.1.17→**0.1.26**。本机 CLI 已是 latest；本次补齐 skill 路由表 / 架构图 / 官方 AI skill（`guanskill install-skill`）。无本 skill 自身护城河逻辑变更。`guanwf` `--confirm` 门禁沿用 0.1.820，本批无新破坏性变更。护城河零删减。

### Changed

- **官方全家桶 07-25～08-13 对齐**（`@guandata/guanskill@0.1.17→0.1.26`）。路由总表、manifest/README/package/marketplace 版本 pin 全部刷新：
  - **`guancli` 1.0.43 → 1.0.51**：指标搜索多关键词（名称/业务口径/业务属性，回显命中位置与优先级）+ `auth status` 遵循根级 `--profile`/`GUANCLI_PROFILE` + 卡片预览应用页面默认筛选（多页面映射须确认）+ 可用卡片内重命名表头筛选 + **`insight page/card` 仪表板智能洞察** + **`insight agent` Dashboard Agent 问答**（与 ChatBI 主题洞察相互独立）+ **指标查询加速回显**（>1000 行默认落文件）+ 按 Domain/URL 定位 Profile + 子表追加突破 10000 行。
  - **`guanvis` 0.1.33 → 0.1.38**：`preview` 默认精简摘要（完整结果落工程目录，**依赖旧版完整输出的脚本必须 `--full`**）+ 发布后返回页面访问地址 + 图表/页面视觉 DSL 大幅扩展（背景图本地上传、筛选栏/卡片组/Tab/表格主题/柱宽圆角等）+ 发布前 **`fdId` 线上活性校验** + **新增 `live` 系列**（桌面端 对话式构建：`live project validate/publish` 走完整 DSL；仅 KPI/基础柱折/明细表才用 `live page/card` 低延迟路径，**不得用 P0 命令模拟自定义图表**）+ 指标图/进度图/迷你图/地图等专项属性 + 系统图标查询引用。
  - **`guanetl` 0.1.21 → 0.1.27**：写操作回显实际目标环境 + `task cancel` 变更前提示 + 多节点并行 preview + 运行中任务可直接跟踪（无需管理员全局任务权限）+ 执行后核验新增输出字段已物化可查 + **输出落位闭环 / JOIN 未知类型拦截** + `save` 影响报告字段级变更明细 + 首次运行后临时输出集完成生成再做字段检查。
  - **`guanwf` 0.1.822 → 0.1.826**：**Python 节点输出可绑定/追加已有数据集**（保持下游引用稳定）+ 输出落位闭环（目录预检 + 目标资源存在性）+ 修复输出绑定字段错位。`--confirm` 门禁沿用 0.1.820。
  - **`guands` 0.1.23 → 0.1.26**：填报表单 **TABLE 子表及子表字段** + 保真迁移空选项下拉/系统保留名业务字段 + 目录树 keyword+depth + 填报数据集结构同步增强 + 表单原样更新数字格式补入修复。
  - **`guanmetric` 0.1.3 → 0.1.8**：**`metric-tree` 指标树 CRUD**（创建/查看/改名/移动/`update-config`，维度拆解/公式拆解/复合展开，写操作预览计划 + 原地更新）+ **`accelerate` 查询加速管理**（`create`/`edit`/`priority`/`delete`，筛选可用 `--filter-json`/`--filter-file`）；加速命中回显与 `metric accelerate list` 仍走 `guancli`。
- **Part B 实证基线声明刷新至 `guancli@1.0.51`**；Part B 实测边界 callout 补 0.1.21–0.1.27；Part D guanvis 公网版本引用刷新至 0.1.38，并注明 `live` 与 C-12/60004/phoneLayout 并存（live 不覆盖 custom chart）。
- **架构图刷新**（`docs/architecture.svg` + PNG 重渲）：6 卡版本号刷到 08-13 批次（**1.0.51 / 0.1.38 / 0.1.27 / 0.1.826 / 0.1.26 / 0.1.8**）；标题版本 v3.1.8→v3.1.9、日期改 2026-08-19、「本 skill」徽章 3.1.8→3.1.9；guanvis 卡能力行改为「live · checkout 回写」，guanmetric 卡改为「指标树 · 查询加速」；guanwf 卡保留「实例诊断 · --confirm 门禁」。
- 版本号 3.1.8 → 3.1.9（SKILL.md frontmatter + 版本行 + 自身行 / manifest.json / package.json / marketplace.json / AGENTS.md / README 双语徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.6 归档至本 CHANGELOG）。
- **本机官方 AI skill 刷新**：`guanskill install-skill`（此前停在 2026-07-26，落后 CLI 约 8 个版本，缺 `live` / Dashboard Agent / 指标树文档）。PromptScript 不支持全局安装，属官方 installer 已知噪声，不影响 Cursor/Claude/Codex。

### Notes

- 本次为**官方对齐 patch**（07-25～08-13 九个聚合包合并记一版，无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。`guanvis live` / `guancli insight` / `guanmetric metric-tree` 属官方家族新命令，本 skill 的响应是路由表标注 + 与 C-12/Part D 并存注记，自身能力边界不变。
- `guanvis preview` 默认输出从完整 payload 改为精简摘要是**官方 CLI 行为变更**（0.1.34），依赖旧版完整 stdout 的脚本必须加 `--full`；本 skill 模板未依赖该 stdout，无需改脚本。

## [3.1.8] — 2026-07-24

> 官方全家桶 **07-15 + 07-24 两批次一次性对齐** patch（两批合并记一版）—— **`guanwf` 带破坏性变更（写操作 `--confirm` 门禁，0.1.820 引入）** 随批延续至 **0.1.822**；07-24 批 `guanetl`（→0.1.21）与 `guanmetric`（→0.1.3）也首次跟进（07-15 本批未动）。本机 `npm i -g @guandata/guanskill@latest`（0.1.12→**0.1.17**）+ `guanskill install-skill` 已落地，官方 skill 定义（含统一入口 `guandata-cli-suite`）同步刷新。护城河零删减。

### Added

- **路由层新增官方 `guandata-cli-suite` 并存注记**：`guanskill` 0.1.14 起官方自带「统一入口」skill（六行意图路由表 + 安装引导 + `guancli auth status` 认证检查），与本 skill 🧭 路由层的**分派职能重叠**。判定为并存不冲突、护城河不受影响——官方那份只答「用哪个组件」，本表额外承载**版本 pin + 能力清单 + 实测边界**（`guanetl` 0.1.14 起无 `delete`、`guanwf` 0.1.820 写操作要 `--confirm`、`guanvis` 0.1.29 官方联动与 C-12 兜底脚本的并存关系、`guands` 0.1.21 Excel 多 Sheet 必须显式 `--sheet` 等，官方 suite 一条不带），Part B–E 更是整个不覆盖。处理方式沿用 v3.1.5 对 guanvis 0.1.29 联动重叠的先例（并存注记 + 未实测确认覆盖不删护城河）。

### Changed

- **官方全家桶 07-15 + 07-24 两批次对齐**（`@guandata/guanskill@0.1.12→0.1.17`）。路由总表、manifest/README/package/marketplace 版本 pin 全部刷新（每组件展示自 v3.1.6 基线以来的净变更，跨 07-15 中间批 + 07-24 最新批）：
  - **`guanwf` 0.1.7 → 0.1.822**（跨 07-15 的 0.1.820 + 07-24 的 0.1.822；**版本号直跳非笔误**——官方换构建号方案，npm registry 实证；semver 上 82x > 7，`@latest` 解析正常。**8.2.0 兼容线，破坏性变更由 0.1.820 引入**）：① **所有写操作新增 mutation 安全门**——`save`/`save-draft`/`run`/`schedule set｜enable｜disable` 必须先 `--dry-run` 看计划、再 `--confirm`（兼容 `--yes`）才真执行，**既有自动化脚本需同步更新**；② 工作流参数 DSL（`Workflow.Params` → `processDefinitionJson.globalParams`，`ParamRef`/`DynamicParamRef`/`DataDrivenParamRef`）+ 运行时 `--param` 覆盖 + 参数三方合并；定时/事件调度支持可重复 `--param key=value`，更新单参数时保留其他显式值与默认值；③ 结构化 TaskNode DSL（DATASET/SHELL/HTTP/SQL/PARAMETER_ASSIGNMENT/SWITCH/LOOP）+ 未知字段无损 passthrough（`task.json`）；`create --type` 增 HTTP/SQL；`node add` 节点脚手架（只生成节点目录 + 可粘贴片段，不改 `workflow.go` AST）；④ 实例诊断 `instance list/tasks/logs/latest` + 完整日志分页 + 失败子工作流递归日志 + `instance resume-failed`；⑤ **失败恢复语义修正**——恢复节点的全部 DAG 后继都会重跑（含先前已 SUCCESS 的后继，对范围内已成功 PROCESS 后继显式 `REPEAT_RUNNING`），旧文「已成功节点不重跑」不准确；恢复种子状态 = FAILURE/STOP/KILL/NEED_FAULT_TOLERANCE；⑥ **按 8.2.0 后端能力收口**：SHELL/LOOP 在创建/导出/保存前明确拒绝；`DatasetNode` 只刷新已有数据集（空 `datasetId` 误接受已修，创建/写入目标集需用 DATAFLOW/DB_DATAFLOW）且刷不了 `DATA_SET_OFFLINE_DEV`（改用 `SubWorkflowNode`）；`ParameterAssignmentNode` 的 DATASET 来源不能选直连集（60006，改 `DataSourceType: "DATABASE"` + 数据账户）；⑦ **凭据安全强化**：`task.json` 统一当前用户受限权限、精确合并基线 `_parent_merge_snapshot.json` 自动进工作区 `.gitignore`、HTTP URL 查询凭据不落普通权限源码、日志键值凭据脱敏；⑧ 修 8.2.0 DB Dataflow 预览误用 v1 接口致任务长期 PROCESSING（改走 Core v2 提交 + 通用任务轮询/取消）。新增官方 reference `guanwf/references/TASK_NODE_CONTRACTS.md`（节点字段合约）。**⑨ 0.1.822（07-24）**：工作流依赖与血缘分析效率优化（复杂编排的依赖/血缘检查等待更少）+ 完善已有工作流的原地编辑保护（避免影响原有调度、权限与引用）。
  - **`guands` 0.1.19 → 0.1.23**（0.1.21 同日两连发 + 07-24 的 0.1.23）：**`account rename` 数据连接账号安全原地改名**——保留 acId、凭证、权限和已有数据集引用，更新后自动回读确认，底层不支持或回读不一致直接报错，**禁止删除后重建**；**`dataset primary-key set/clear` 独立主键设置/清空能力**（从 `update-setting --primary-keys` 迁出；修改后等待数据重写任务完成并回读验证）；**`dataset refresh` 识别并跟随已有更新任务**避免重复提交，等待/覆盖刷新/任务失败后的最终状态判断更准确（互斥操作只阻塞而不被当成已有更新成功，`--overwrite` 不合并未知模式任务）；**`dataset import` 默认等待任务到终态并返回真实结果** + 提前识别扩展名与内容不一致的文件（伪装成 `.csv` 的 Excel/ZIP/OLE），减少异步失败与乱码数据集；**Excel 导入/追加/替换支持明确选择 Sheet**——单 Sheet 自动选、多 Sheet 必须 `--sheet` 指定一个，避免隐式合并造成数据错误；资源 ID 校验与创建结果解析增强，写操作输出契约更清晰。**0.1.23（07-24）**：**数据连接配置支持安全原地更新**（可先预览并校验变更再落地，延续 `account rename` 的原地治理思路）+ **填报表单支持导出、编辑和重命名**（更新时保留已有字段与数据）+ **填报表单目录管理**（创建目录 + 在目录间移动表单）。
  - **`guancli` 1.0.39 → 1.0.43**（1.0.40 + 07-24 的 1.0.43）：**`card preview` 保留多级表头层级并生成稳定唯一列名**——结构化输出（JSON/CSV/Excel）列名改用 `父级 > 子级 > 叶子` 完整路径（标题自带 `>` 编码为 `\>`，完整路径仍重名则追加 ` [2]` 稳定后缀），`--columns`/`--sort-*` 优先接受大小写精确的完整路径、末级标题唯一时兼容旧写法，同环比/日期层级等复杂交叉表的导出/选列/排序更准确；**卡片自带筛选字段元数据时不再强制读取数据集字段**，权限受限场景也能正确应用筛选并完成预览；**`form update` 载荷必须携带全部业务主键字段**（内置 `c_uid` 除外），CLI 只做字段名映射与请求透传、不读当前行也不补齐主键。**1.0.43（07-24）**：**Token 登录引导与状态校验更准确**（配置或凭证异常更容易发现）+ **多资源读取效率优化**（Agent 分析页面、数据集与指标时响应更快）。
  - **`guanvis` 0.1.30 → 0.1.33**（0.1.31 + 07-24 的 0.1.33）：新增 **`page.setFilterPanelLayout()` 仪表板筛选栏布局配置**（网格/流式排列、间距、内边距、标签位置、操作区位置；只管纯布局字段，颜色/字体/背景/控件视觉仍归主题，术语「快捷筛选区」→「筛选栏」）；**增强已有仪表板 checkout 后的编辑与回写**——`updateMetric`/`patchMetric` 在保留线上未修改配置的基础上稳定回写（对比 `setRows/setMetrics` 整 zone 重建不继承格式且报 warning）；**覆盖页面前的备份不再额外包含上游数据集和数据账号**，减少普通用户因上游资源权限不足而无法更新页面的情况（备份含 Page 及其组成资源，「备份未成功即中止覆盖」闸门仍在）；新增字段显示名 `alias` 与 Card 标题相互独立的说明（`f("营收", { alias })` / `calcField(name, formula, { alias })`，`SINGLE_VALUE`/`KPI_CARD`/`KPI_TREND`/仪表盘进度类尤其明显）。**0.1.33（07-24）**：**指标图表支持主次指标组与数字分组**（指标展示层次更清晰）+ **发布前预检无效资源、未挂载卡片与生成错误**（页面发布更稳）+ **复杂页面编辑与大型资源导入效率进一步提升**。
  - **`guanetl` 0.1.19 → 0.1.21**（07-15 本批未动，07-24 首次跟进）：**JOIN 字段类型检查覆盖预览、保存和运行全过程**（不再只在 `export` 阶段静态检查，数据关联类型风险更早发现）+ **复杂 ETL 的字段识别与多级上游诊断更准确、批量检查速度更快**。
  - **`guanmetric` 0.1.1 → 0.1.3**（07-15 本批未动，07-24 首次跟进）：**完善已有指标的原地编辑保护** + **优化 Agent 批量准备与校验指标配置的效率**。
- **Part B 实证基线声明刷新至 `guancli@1.0.43`**；Part D guanvis 公网版本引用刷新至 0.1.33。
- **架构图刷新**（`docs/architecture.svg` + PNG 重渲）：6 卡版本号刷到 07-24 批次（**1.0.43 / 0.1.33 / 0.1.21 / 0.1.822 / 0.1.23 / 0.1.3**，即 guancli / guanvis / guanetl / guanwf / guands / guanmetric）；标题版本 v3.1.6→v3.1.8、日期改 2026-07-24、「本 skill」徽章 3.1.6→3.1.8；guanwf 卡能力行保留 0.1.820 头条「实例诊断 · --confirm 门禁」，让破坏性变更在首图仍可见。
- 版本号 3.1.7 → 3.1.8（SKILL.md frontmatter + 版本行 + 自身行 / manifest.json / package.json / marketplace.json / AGENTS.md / README 双语徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.5 / V3.1.4 归档至本 CHANGELOG）。

### Fixed

- **补回 v3.1.7 漏刷的 5 处「肉眼可见面」**：v3.1.7 只 bump 了机器可读 pin（frontmatter / manifest / package）+ README 徽章，遗漏 ① **SKILL.md H1 标题仍「马甲实战版（V3.1.6）」**（该后缀是 v3.1.6 引入的，v3.1.7 未跟——文件第一行、最显眼）② SKILL.md 顶部版本行仍 V3.1.6 ③ SKILL.md 路由表「本 skill」自身行仍 3.1.6 ④ `.claude-plugin/marketplace.json` 仍 3.1.6 ⑤ AGENTS.md `metadata.version` 仍 3.1.6；另有架构图（标题 + 「本 skill」徽章）与 README 双语 alt 仍 v3.1.6 且仍宣传已迁出的餐饮公式库。正是 ota-skill HARD GATE 点名的那类最易漏面（机器读的 pin 有工具兜、人眼看的面全靠自觉），本版一并收齐。
- **架构图「支柱 ③ · 业务层」改为指针卡**：该支柱四个子块（60+ SQL / DWD 宽表范式 / 39 生产 ETL 索引 / 字段词典）在 v3.1.7 已整体迁至 majia-huiyuan，但图未跟改、首图一直在宣传不在本仓的内容。改为「→ 已迁至姊妹库 majia-huiyuan」指针 + 公式库 9 分册概览 + 咖啡连锁模拟中台（54 数据集 / 25 ETL / 12 看板）+ 分仓原则（工具与踩坑手册在 guanyuan，数据与公式在 huiyuan），版面不变、口径属实、顺带给姊妹库引流。
- **架构图 footer 移除 `npm i @supermajia/majia-guanyuan`**：该包在 npm 停在 **2.1.4**（2026-05-15，早于 v3.0.0 重构、仍带已退役的 `guandata.py`），照着装会拿到落后两个大版本的 skill。footer 现只留 `gh skill install` / `npx skills add` / `/plugin marketplace add` 三条真实可用路径，与「npm 不进默认 Release Chain」的既定决策一致。

### Notes

- 本次为**官方对齐 patch**（07-15 + 07-24 两批合并记一版，无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。`guanwf` 的 `--confirm` 破坏性变更属**官方 CLI 行为**变化，本 skill 的响应是路由表标注 + 版本记录提示，自身能力边界不变，故仍按 patch 处理；本 skill 未在任何示例中出现无 `--confirm` 的 guanwf 写命令（工作流整体路由给官方），无需改写示例。
- **本机安装拓扑清理**：发现顶层残留一份独立安装的 `@guandata/guancli@1.0.39`，与伞包 `guanskill` 自带的 1.0.40 抢同一个 `guancli` bin。当时伞包侥幸赢得 bin（`guancli version` = 1.0.40），但这是「本地副本常滞后」同源陷阱的新变体——不同于 SOP 已记录的「双 prefix」型，这是**同 prefix 下子包与伞包并存**型，`npm i -g @guandata/guancli` 会让它翻身盖住伞包。已 `npm uninstall -g @guandata/guancli` 清除（注意：卸载会连带删掉共享的 `guancli` bin symlink，需重跑 `npm i -g @guandata/guanskill@latest` 修复），现全局树只剩伞包一个顶层条目，六个 bin 全部解析到伞包内嵌版。07-24 批 `0.1.16→0.1.17` 复测本机全局树仍只有伞包一个顶层条目、无独立子包残留，本次升级干净无冲突（`guancli version` = 1.0.43）。

## [3.1.7] — 2026-07-12

> **餐饮 BI 公式实战库迁出至独立仓库 [majia-huiyuan](https://github.com/maojiebc/majia-huiyuan)** —— 与咖啡连锁模拟数据中台（54 数据集 / 25 ETL / 12 看板，原 examples/workshop513，07-12 早间已先行迁出）合并为「开源会员运营家底」项目，持续迭代，新仓自带 AI Agent 友好层（llms.txt / AGENTS.md）。

### Changed
- `references/restaurant-bi-formulas/`（README + 9 分册）内容整体迁移至 majia-huiyuan `公式库/`，原路径仅留指针 README；公式库内容零修改。
- SKILL.md：公式库路由行（L48）与明细表（10 行链接）全部改指新仓；frontmatter version 3.1.7。
- README / README.en / AGENTS.md / llms.txt / manifest.json / package.json：公式库描述与目录树同步改为指针口径；版本徽章与版本记录段轮换。
- `references/ai-native-ads-design.md`：对公式库的 3 处引用改为跨仓链接。
- 分工定案：**工具与踩坑手册在 majia-guanyuan，数据与公式在 majia-huiyuan**。

## [3.1.6] — 2026-07-10

> 官方全家桶 07-08/07-10 批次对齐 patch —— **家族 5→6 员，`guanmetric` 指标写操作组件首次入桶**。本机 `npm i -g @guandata/guanskill@latest`（0.1.10→0.1.12）+ `guanskill install-skill` 已落地，官方 6 个 skill 定义同步刷新。护城河零删减。

### Added

- **`guanmetric` 0.1.1 首次入桶（2026-07-08 发布 0.1.0、07-10 发布 0.1.1）**：指标写操作独立 CLI，承接指标创建/编辑/删除（`create --file`/`edit <metric_id> --file`/`delete`，均支持 `--dry-run`）、指标主题/指标目录创建（`project-create`/`dir-create`）、公共维度管理（`public-dim create`）；**指标 Excel 标准化** `template normalize` 把客户指标清单整理为标准模板 + 校验报告（0.1.1 增强：按原子/复合/多类衍生指标拆分标准模板 + 汇总 sheet 总览待建指标/行状态/问题说明 + 批量创建前校验与下一步提示）。**指标查询/数据读取仍由 `guancli` 处理（指标读写分家）**。
- 路由总表新增 `guanmetric` 行；一句话路由补「指标建/改/删 + 指标主题/目录 + 公共维度 → `guanmetric`」；README 前置依赖表 + ✨ 效果清单同步补 guanmetric；SKILL.md frontmatter `openclaw.install.bins` + 官方全家桶更新 SOP（Step 0 版本检查 / Step 2 落点 / Step 3 changelog 循环）补 guanmetric。

### Changed

- **官方全家桶 07-08 批次对齐**（`@guandata/guanskill@0.1.11→0.1.12`）。路由总表、manifest/README/package/marketplace 版本 pin 全部刷新：
  - **`guancli` 1.0.38 → 1.0.39**：`etl get` 可读输出新增**有效调度状态**（综合 `config.enableSchedule`、`triggerType`、CRON 和上游级联开关判断真实自动触发状态，避免 `schedule --disable` 后底层触发字段残留造成误判）；工作流资源查询能力增强（工作流目录、节点和执行相关信息，便于排查数据流编排）；**指标创建/编辑等写操作迁移到独立 `guanmetric` 组件，指标能力收敛为只读**（角色列从「指标 CRUD」改「指标查询（只读）」）。
  - **`guanvis` 0.1.29 → 0.1.30**：**支持 checkout 线上页面到本地工程**，增强已有仪表板的编辑、差异查看和回写流程；动态维度、动态指标和拆分图表构建能力；筛选器分组和开关类检查；`pack`/`preview`/`lint` 诊断增强（提前发现资源 ID、布局、联动和覆盖相关问题）。
  - **`guanetl` 0.1.18 → 0.1.19**：新增 **`move`** 命令（移动智能 ETL 到指定目录，接口异常时读回确认结果）；`run` 新增 **`--run-upstream`** 与配套 `--dry-run`（递归解析上游链路、按拓扑顺序执行并等待每个节点完成）；`run --wait` 遇同一 ETL 已在运行的 40001 响应改为查找并等待现有任务（减少级联触发后重复 run 的误判失败）；`export` 静态检查新增 JOIN 键类型不一致 warning（STRING/LONG 隐式 coercion 风险）。
  - **`guands` 0.1.18 → 0.1.19**：数据集支持**追加数据和按条件/全量清理数据**（维护 CSV/Excel 导入类数据集）；**schema 同步、自动同步结构开关和字段更新预校验**（源表结构变化后省手工）；批量新增计算字段 + 分组字段/展示名/字段来源识别增强；从填报表单创建数据集；数据集行列权限配置查看；目录校验、依赖提示、任务历史和抽数结果诊断增强。
  - **`guanwf` 0.1.6 → 0.1.7**：工作流离线开发能力增强（文件夹、实例、权限、告警和调度命令）；新增**依赖分析、执行计划和依赖校验**（把一批作业编排为统一调度主工作流）；数据流保存和合并补子工作流、事件调度和恢复场景。
- **路由总表结构性收敛**：`guancli`/`guanvis`/`guanetl`/`guands` 行的历史版本注记（1.0.32–1.0.36 / 0.1.24–0.1.28 / 0.1.14–0.1.18 / 0.1.15–0.1.18）压缩合并进正文能力描述，只保留最近批次的加粗注记，防路由表长成版本墙；`guanwf` 的 🆕 徽标让位给新成员 `guanmetric`。
- **Part B 实测边界 callout 追加 0.1.19 note**（move / run --run-upstream / 40001 等待 / JOIN 键类型 warning）；Part B 实证基线声明刷新至 `guancli@1.0.39`；Part D guanvis 公网版本引用刷新至 0.1.30。
- **架构图重画 6 件套**（`docs/architecture.svg` + PNG 重渲）：官方家族块 5 卡扩 6 卡（新增 guanmetric 带 NEW 徽章），各卡版本号刷新到 07-08/07-10 批次（此前架构图版本号停在 v3.1.0 时代的 1.0.32/0.1.23/0.1.13/0.1.4/0.1.14，guanetl 卡还残留已移除的 `delete` 命令——一并修正）；README 架构图 alt 同步 v3.1.6 + 6 件套口径。
- 版本号 3.1.5 → 3.1.6（SKILL.md / manifest.json / package.json / marketplace.json / AGENTS.md（current family = 6）/ README 徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.3 归档至本 CHANGELOG）。

### Notes

- 本次为**官方对齐 patch**（无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。guanmetric 入桶属官方家族结构变化，本 skill 的响应是路由层扩条目 + 文档口径刷新，自身能力边界不变，故仍按 patch 处理。
- guancli 指标写操作迁出后，历史版本注记里「metric create/edit/delete（1.0.32 起从只读转可写）」的表述已随收敛移除——当前口径以 1.0.39 的读写分家为准，避免误导用户在 guancli 里找指标写命令。

## [3.1.5] — 2026-07-01

> 官方全家桶 07-01 批次对齐 patch。纯基线对齐，护城河零删减。本机 `npm i -g @guandata/guanskill@latest`（0.1.8→0.1.10）+ `guanskill install-skill` 已落地，官方 5 个 skill 定义同步刷新。

### Changed

- **官方全家桶 07-01 版本对齐**（`@guandata/guanskill@0.1.10`，2026-07-01 发布）。本 skill 路由总表、manifest/README/package/marketplace 里的官方版本 pin 全部刷新：
  - **`guancli` 1.0.36 → 1.0.38**：新增 **Personal Access Token (PAT) 登录方式**，支持在自动化、CI 或无浏览器环境中用 PAT 完成认证；`auth` 相关命令增强 PAT profile 的状态展示和修改保护（避免把 PAT 配置误当普通登录处理）；API 调用按当前认证上下文选身份，提升 PAT 场景下 ChatBI/指标/资源接口稳定性。（1.0.37 与 1.0.38 同内容，官方连发两版。）
  - **`guanvis` 0.1.28 → 0.1.29**：**筛选器级联联动**（上游筛选约束下游筛选项）；画布布局可放置筛选器；**自定义图表的数据视图可作点击联动来源、页面筛选器可过滤自定义图表**；表格卡片支持只配维度字段，`init` 支持多数据集页面数据集别名；比较卡支持本期/对比期输出，发布覆盖保护可识别并修复异常线上资源、必要时跳过覆盖备份。
  - **`guanetl` 0.1.17 → 0.1.18**：创建 ETL 时目录类型诊断更清晰，识别误用工作流/经典数据流目录并提示使用智能 ETL 目录；更新智能 ETL / 数据集输出目录 / 工作流目录边界说明。
  - **`guands` 0.1.17 → 0.1.18**：`dataset import` 支持按列指定字段类型；`dataset replace-data` 增加 `--encoding` 和 `--delimiter`；导入参数校验忽略未导入列的类型提示。
  - **`guanwf` 0.1.6 无变化**（本轮 07-01 批次未发新版）。
- **路由总表能力描述升级**：`guancli` 行补 PAT 登录方式 + auth PAT profile 保护（1.0.38）；`guanvis` 行补筛选器级联联动 + 画布放筛选器 + 自定义图表 dataView 作联动来源/页面筛选器可过滤自定义图表 + 表格卡只配维度 + 比较卡本期对比期（0.1.29）；`guanetl` 行补 0.1.18 目录类型诊断；`guands` 行补 0.1.18 import 按列指定类型 + replace-data 编码/分隔符。Part B 的 🧪 实测边界 callout 追加 0.1.18 note。
- **Part C-12 selector 联动注记**：`guanvis` 0.1.29 官方新增「页面筛选器过滤自定义图表 + custom chart dataView 作点击联动来源」——在模板包 `patch_selector_linkage.js` 处加注：新页可先试官方 selector 联动，覆盖到位则该兜底脚本可省；旧版/未覆盖场景仍保留脚本（官方能力未净零实测，暂并存，不删护城河）。
- 版本号 3.1.4 → 3.1.5（SKILL.md / manifest.json / package.json / marketplace.json / AGENTS.md / README 徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.2 归档至本 CHANGELOG）。

### Notes

- 本次为**官方对齐 patch**（无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。guanvis 0.1.29 的 selector↔custom chart 官方联动虽与 Part C-12 兜底脚本重叠，但未做净零实测确认其完全覆盖，故仅加并存注记、不删模板脚本。

## [3.1.4] — 2026-06-26

> 官方全家桶 06-24 批次对齐 patch。纯基线对齐，护城河零删减。本机 `npm i -g @guandata/guanskill@latest`（0.1.7→0.1.8）+ `guanskill install-skill` 已落地，官方 5 个 skill 定义同步刷新。

### Changed

- **官方全家桶 06-24 版本对齐**（`@guandata/guanskill@0.1.8`，2026-06-24 发布）。本 skill 路由总表、manifest/README/package 里的官方版本 pin 全部刷新：
  - **`guancli` 1.0.35 → 1.0.36**：`metric` 新增指标主题与指标目录创建能力，便于直接准备指标管理结构；补充 SuperApp 创建指导（`guancli app create`），帮助按应用/页面场景组织 BI 配置；页面资源搜索与结果展示增强，按名称或 ID 查找页面更稳定、更易读。
  - **`guanvis` 0.1.27 → 0.1.28**：修复自定义图表重复生成数据视图卡片的问题，减少资源包中的冗余或冲突配置（触及 Part B-17 / Part C 自定义图表注入区，但属官方侧 bugfix，本 skill 打法不变）。
  - **`guanetl` 0.1.16 → 0.1.17 / `guands` 0.1.16 → 0.1.17 / `guanwf` 0.1.5 → 0.1.6**：三者本轮均仅 `install-skill` 适配 WorkBuddy 配置目录，CLI 行为无变化。
- **路由总表能力描述升级**：`guancli` 行补指标主题/指标目录创建 + SuperApp 创建指导（`app create`）+ 页面搜索/展示增强（1.0.36）；`guanvis` 行补自定义图表重复数据视图卡片修复（0.1.28）。Part B 的 🧪 实测边界 callout 追加 0.1.17 note（仅 WorkBuddy 安装兼容、ETL 行为无变化；历史 0.1.12–0.1.16 编年史保留不动）。
- 版本号 3.1.3 → 3.1.4（SKILL.md / manifest.json / package.json / README 徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.1 归档至本 CHANGELOG）。

### Notes

- 本次为**官方对齐 patch**（无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。

## [3.1.3] — 2026-06-22

> 官方全家桶 06-17 批次对齐 patch，并把上一版后挂在 `main`、未单发的 rank9 保守去冗余一并出版。纯基线对齐 + 无风险去冗余，护城河零删减。触发来源：`guanyuan-weekly-version-watch` 每周一巡检（2026-06-22 命中 06-17 批次 drift）。

### Changed

- **官方全家桶 06-17 版本对齐**（`@guandata/guanskill@0.1.7`，2026-06-17 发布）。本 skill 路由总表、Part B 实测边界、manifest/README/package 里的官方版本 pin 全部刷新：
  - **`guancli` 1.0.34 → 1.0.35**：`login status` 改用服务端 profile 校验登录状态，减少本地缓存状态误判；数据集字段输出新增 raw name 与 alias/displayName 疑似误用提示，便于 ETL 和指标配置前排查字段引用；`metric by-dataset` 增强数据集下游指标查询。
  - **`guanvis` 0.1.26 → 0.1.27**：`publish` / `upload` 发布前不再对 Card 做额外导入探测，减少无权限或跨环境场景下的误拦截；覆盖保护说明同步明确 Page 级覆盖检查与资源包上传边界。
  - **`guanetl` 0.1.15 → 0.1.16**：新增 `save --dry-run` 保存影响预览基础能力；`run` 执行前提示上游数据集失败状态，降低基于异常上游继续执行的风险；`schedule` 修复上游触发调度的默认输入处理；`export` / `save` 增强输入字段类型校验，`preview` 提示 LEFT JOIN 桥接列全空样本。
  - **`guands` 0.1.15 → 0.1.16**：`dataset list` 统一使用目录搜索接口，提升目录筛选和列表结果的一致性。
  - **`guanwf` 0.1.5 无变化**（本轮 06-17 批次未发新版）。
- **路由总表能力描述升级**：`guancli` 行补 `login status` 服务端校验 + 字段 raw name/alias 误用提示；`guanvis` 行补 0.1.27 发布探测放宽；`guanetl` 行补 `save --dry-run` + `run` 上游失败态 + `preview` LEFT JOIN 全空告警；`guands` 行补 `dataset list` 目录搜索。Part B 的 🧪 实测边界 callout 追加 0.1.16 note（历史 0.1.12–0.1.15 编年史保留不动）。
- **rank9 保守去冗余**（上一版后挂 `main` 未单发，随本版一并出；专业评审团 23-agent 对抗校验后定案：Part B/C 已是良构，仅 2 处零风险同行去重安全可做、外迁候选全部 defer）：B-0.5 修复确认横幅压成一行指针、去掉第三次复述；B-11 `transformV2ToV3` 陷阱清单压成「头号坑 `sql`≠`sqlScript` 内联 + 完整 4 条见 part-b-sdk.md」，并修正旧文「7 步关键陷阱」却只列 4 条的口径不符。护城河（B-1 API 全图 / B-2.4-2.6 判断表维度名 / B-7.0+7.1 删除安全闸 / B-9 报错速查 / B-13 红线 / B-4 sqlScript 安全网 / B-0.5 逃生配方 / 各小节内联 ⚠️）一字未动。
- 版本号 3.1.2 → 3.1.3（SKILL.md / manifest.json / package.json / README 徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.1.0 归档至本 CHANGELOG）。

### Notes

- 本次为**官方对齐 patch**（无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。

## [3.1.2] — 2026-06-17

> 本版由一次 8 视角专业 skill 评审团（每条发现经对抗式校验 + 红队综合）驱动。纯 correctness + safety + hygiene patch，护城河内容零删减。

### Fixed

- **🔴 删除顺序矛盾实测定案（P0 correctness）**：评审团发现 `SKILL.md` 对「ETL + 其输出数据集」的删除顺序自相矛盾——B-0.5 清理坑（line 219）与 Part D 删除段写「先删 ETL、反过来撞 6001」，而 B-7.1 / B-〇 step 10 / B-1 API 全图写「先删 ds、反过来撞 2002」。**2026-06-17 在 workshop513 真实实例做净零回归实测**（建两个一次性独立 DATAFLOW ETL、各测一个方向、测完全删）：
  - `etl-first`（输出集还在就 `DELETE /api/etl`）→ **`2002 输出数据集已存在` 失败**；
  - `ds-first`（先 `DELETE /api/data-source/<输出dsId>`，ETL 还在）→ **`DataSource deleted` 成功、不报 6001**；再 `DELETE /api/etl` → 成功。
  - 裁决：**B-7.1 / line 233 / 255-256 正确（ds-first），line 219 与 Part D 删除段记反了**。已统一到 ds-first，并在 B-7.1 加实测复核锚点；澄清 `6001 依赖于该数据集` 只属删*输入*数据集或 churn `NOT_FOUND` 幽灵场景，不属正常输出集清理。删掉了草案误提的「按错误码自动判别顺序」兜底规则（红队证伪：套到 line 219 会反向推翻已实测的 ds-first）。
- **`guanetl delete` 命令引用清理**：README.md / README.en.md 路由表把 0.1.14 已移除的 `guanetl delete` 从命令串删除（本轮实跑 `guanetl --help` 确认 delete 不在命令列；README 自身 V3.0.5 changelog 已写「移除 delete」，路由表与之自相矛盾）。
- **References 目录行数回填**：`## 📚 References 目录` 表里 8 条偏差 >20% 的 `~N` 行数估值回填（part-c-html-dashboard ~390→~620、part-e ~620→~760、ai-native ~340→~260、restaurant 02 ~350→~700 / 03→~240 / 04→~410 / 05→~160 / 06→~350、restaurant README ~90→~70），保留 `~` 约等号语义。
- **餐饮库锚点死链**：`restaurant-bi-formulas/README.md` 链向 `01-date-and-time.md#时间宏`，但该标题含全角括号 + emoji、auto-slug 不会是 `时间宏` → 加 `<a id="时间宏"></a>` 显式锚点（renderer 无关）。

### Changed

- **`page?force=true` 级联删页纳入 B-7.0 删除安全闸（P0 safety）**：Part D 删除段把「`DELETE /api/page/<pgId>?force=true` 唯一可行」补成条件句——级联删整页内嵌卡片且不可逆，须用户逐项确认；**仅当本地保有该 page 的 guanvis 源（`page.js` / card 定义）可 republish 重建时确认即可、无需对账；BI UI 手搭、本地无源的发布页按不可逆 DELETE 走 B-7.0 完整对账**。B-13 红线（line 667）DELETE 括号补上 `/api/page/<id>?force=true`。
- **跨工具 / 橱窗元数据 drift 修正**：`AGENTS.md` 三处（frontmatter 示例 `metadata.version` 3.0.0→3.1.2、`~940 lines`→`~1060 lines`、家族列表给 `guanadmin`/`guanexport` 加「2026-06-04 退出、当前 5 件」括注，不删历史叙述）；`.claude-plugin/marketplace.json` 橱窗描述去掉已退役 Part A、补 Part D/E/ADS，`version` 1.6.0→3.1.2。
- **`description` 瘦身**：删末尾「Claude Code/OpenClaw/Codex/Hermes 通用。」（已在 manifest.compatibility 四端声明），脱离 974/1024 上限区。红队判定「治理 vs 重搭」是 AI-native ADS 差异化指纹，保留不删。
- `config.example.json` 加 `_note` 说明它对 v3 已是死字段（认证走 `guancli auth login`），但**保留字段不删**——`bin/install.js` uninstall 逻辑用它比对用户是否改过 config.json、改过则删前自动备份。
- 版本号 3.1.1 → 3.1.2（SKILL.md / manifest.json / package.json / README 徽章 / 架构图 alt）；顶部 🆕 callout 与 📋 版本记录段按发布纪律收敛到最新 3 条（V3.0.0 callout / V3.0.5 记录归档至本 CHANGELOG）。

### Notes

- 评审团 8 视角评分（0-10）：domain-correctness 7 · safety 7 · information-architecture 7.5 · positioning 7.5 · ai-consumability 7.5 · spec 7.5 · triggering 6 · token-economy 6。40 条原始发现经对抗校验保留 23 条。
- **未纳入本版**（拆下个 release，须先 P0 实测定案后再做）：Part B/C 结构性瘦身（去冗余为主、外迁克制）——B-7.1 删除顺序 bash 是 P0 与瘦身的共同对象，不能并行。红队否决项：description 触发句负信号化（伤公式库召回）、CHANGELOG 早期版本归档（provenance 证据）、判断表维度名下沉（差异化资产）等。

## [3.1.1] — 2026-06-17

### Changed

- **官方全家桶基线对齐到 `@guandata/guanskill@0.1.6`**（2026-06-15 发布）。本 skill 路由总表、Part B 实测边界、manifest/README/package 里的官方版本 pin 全部刷新：
  - **`guancli` 1.0.33 → 1.0.34**：新增 `metric by-dataset`，按数据集 ID 反查直接原子指标并沿指标血缘展开下游复合/衍生指标。
  - **`guanvis` 0.1.24 → 0.1.26**：资源包打包增加配置一致性校验（提前发现重复/冲突资源，降低上传失败和覆盖风险）+ 修复自定义排序 payload 归一化；0.1.25 补资源 ID 命名字母开头指引。
  - **`guanetl` 0.1.14 → 0.1.15**：`save` 增强输出数据集保护、保留级联相关配置，并对追加写入场景的行数据结构提前校验。
  - **`guanwf` 0.1.4 → 0.1.5**：工作流数据流支持 `workflow.go` DSL 模式，统一创建/编辑/导出/预览/保存/运行流程；**新增 Python 节点 DSL 支持和本地校验**；保存采用三方合并以减少覆盖线上已有数据流配置的风险。
  - **`guands` 0.1.14 → 0.1.15**：**新增 `dataset update-fields`**，批量更新字段展示名和注释（命令行参数或 JSON 文件，支持 `--dry-run` 预览）；`dataset import` 增加 `--header-row`/`--encoding`/`--delimiter`；`refresh` 增加 `--overwrite` 全量覆盖模式；修复 `replace-data` 处理 UTF-8 BOM 表头时的 schema 校验误判。
- **路由总表能力描述升级**：`guanwf` 行从「工作流数据流 Dataflow」升级为「工作流（数据流 + Python 节点多节点 DAG）」；`guands` 行补 `dataset update-fields`；`guancli` 行补 `metric by-dataset`；`guanvis` / `guanetl` 行补 0.1.26 / 0.1.15 能力。Part B 的 ⚡ 实测边界 callout 追加 0.1.15 `save` 输出保护增强 note（历史 0.1.12–0.1.14 编年史保留不动）。
- **顶部 🆕 callout + 📋 版本记录**：新增 V3.1.1 条目；按发布纪律将 SKILL.md / README 的版本记录段收敛到最新 3 条（V3.0.4 归档至本 CHANGELOG）。
- manifest.json / package.json / README.md / README.en.md 版本号 3.1.0 → 3.1.1、Skill Version 徽章、架构图 alt 文案版本号同步。
- **「官方全家桶更新 SOP」Step 1 通用化**：升级命令从写死 `npm --prefix /opt/homebrew ... --force` 改为 prefix 无关的 `npm i -g @guandata/guanskill@latest`（先 `npm prefix -g` 确认目标）；「安装路径坑」改写为通用「双装滞后」排查（`which -a guancli` 看多份 + `npm uninstall -g @guandata/guanskill --prefix <多余prefix>` 收敛）——对所有从 ClawHub 安装的用户都正确，不再绑定单台机器的路径。

### Notes

- 本次为**官方对齐 patch**（无本 skill 自身护城河逻辑变更），遵循 SKILL.md「官方全家桶更新 SOP」Step 4 的版本号规则（官方对齐 = patch）。

## [3.1.0] — 2026-06-11

### Added

- **`references/part-c-design-baseline.md`（HTML 看板视觉设计底线）**：吸收 [xiaomingtx666/design-taste-skills](https://github.com/xiaomingtx666/design-taste-skills)（MIT）的「可执行设计底线」方法论（design-taste 通用底座 + design-html A 路径数据应用），按观远三个 HTML 场景定制——C-12 卡片 iframe 模块 / Part D v7 customChart / Part E SuperApp。10 节：模块第一视觉位=数据判断 / KPI 与数值口径（3-4 个 + 28-32px + 单位/时间范围/对比基准）/ 图表真实性硬底线（禁 CSS 高度条假图表，SVG 自绘必须数据驱动 + 基线/刻度/单位）/ 表格底线（行高 36-44px + tabular-nums）/ 视觉 token 硬上限（圆角 ≤8px / 阴影 ≤8px / 间距刻度 / 三层色彩 token）/ 状态文案带业务上下文（safeCols/mountEmpty 升级）/ 信息密度与垂直节奏 / 反 AI 味红线表（命中即重做）/ `guanvis screenshot` 视觉验收 / 与上游和 Part D/E 的关系。核心心法与本 skill 路由哲学同构：**决策交给模型，底线交给文档**。
- **C-12 §11.5 第五层视觉验收**：四层管道验收（打包/卡片清单/custom chart 内容/出数联动）之后新增视觉质量层——`guanvis screenshot` 服务端截图（绕开 Chrome 黑屏问题）+ 速记清单（数据判断第一视觉位 / KPI 口径 / 图表真实性 / 反 AI 味 / 工艺四查）。
- C-12 常见错误表新增一行：「看板能跑但很丑 / AI 味重」→ 按 design-baseline §8 红线逐条对照重做。

### Changed

- **模板 `html_base.css` 按设计底线校准**：`.gd-kpi-value` 22px→**28px**（KPI 主值 28-32px 底线）+ `tabular-nums`；`.gd-list-value` 加 `tabular-nums`；表格 padding 6px→9px（行高 ~38px，落入 36-44px 区间）；`.gd-empty` 扩展 `.gd-error` 状态样式族；头部注释标注 token 约束来源。
- SKILL.md：frontmatter description 加触发词（看板太丑 / AI 味 / 设计底线）；C-12 入口段加 🎨 视觉设计底线引用；References 目录表加新行；路由表 majia-guanyuan 行能力列加「视觉设计底线（反 AI 味红线 + 五层验收）」。
- ATTRIBUTIONS.md 新增原始来源第 4 条：xiaomingtx666/design-taste-skills（MIT）。

### Notes

- 与 Part E §10 SuperApp 官方设计纪律（`npm run design:lint`）**同源互补**：token 上限完全一致（单数字 ≤40px / 圆角 ≤8px / 阴影 ≤8px / 三层 token / tabular-nums / 禁紫蓝渐变）；lint 机械自检打底，design-baseline 补 lint 查不出的口径缺失、文案空洞、反 AI 味。
- 上游四件套只吸收两件：design-ppt / design-pdf / design-html B 路径（营销页）不吸收——majia-guanyuan 不做这些载体。
- 用户首屏版本记录保留 V3.1.0 / V3.0.5 / V3.0.4（V3.0.3 归档至本文件）。

## [3.0.5] — 2026-06-09

### Changed

- **官方全家桶 06-09 版本对齐**：guancli 1.0.32→**1.0.33**（`ds search --id` 精确解析修复）、guanvis 0.1.23→**0.1.24**（**新增 AreaTitle 分区标题 + CardGroup 卡片组布局组件**、`gen-layout-id` 支持 area title、增强布局 DSL/打包/校验）、guanetl 0.1.13→**0.1.14**（**移除 delete 命令** + 修复 save 导出空 `dataSource` 覆盖服务端绑定的 bug + `run --wait` 状态区分 + 修复 export/merge 过程中部分节点字段丢失）。
- 路由总表版本号 + 能力描述刷新：guanvis 行增加 AreaTitle/CardGroup；guanetl 行移除 `delete`、增加 save 修复说明。
- B-0.5 两道墙（edit 空 etl.go + save 输出绑定 guard 误触发）经 workshop513 复测**确认 0.1.14 已修复**，B-0.5 降级为 fallback 参考。
- 清理坑段落适配 guanetl `delete` 命令移除——删 ETL 改走 BI UI 或直接 API。
- majia-guanyuan 版本列 3.0.3→3.0.5 对齐。
- Part D 的 guanvis 版本引用 0.1.23→0.1.24。

## [3.0.4] — 2026-06-05

### Added

- **B-0.5「guanetl `edit` 失效时改现有 ETL 的实测绕过」**：workshop513 一次性 ETL 全链路实测（create→复现空 etl.go→重建→save→回查→delete，净零改动）。确认空 `etl.go` bug 之外的三道连带墙——① 手写重建 etl.go 撞 0.1.13 新增的「输出数据集绑定风险」guard（DSL `BasicOutputDataset*` 表达不出服务端输出 `dsId`）② `save` 合并对身份字段 base 优先（改 ETL 名/输入节点名/输出节点名 3/3 被覆盖）③ 每次 save 输出 `dsId` churn。给出实战路径：纯改名→`guands rename/alias`、改逻辑→不可变重建、高级逃生→手工 `_exported.json`（保留 `dataSource.dsId`）。

### Changed / Fixed

- 修正 Part B 旧 callout 的"`save` 清空线上 ETL 风险"措辞：0.1.13 的输出绑定 guard 实测会**拦下**危险保存（0.1.12 无 guard 才有清空风险）。
- 记录 BI API 为 **cookie/session 认证**（`Authorization: Bearer` / `X-AUTH-TOKEN` 直连 401，别拿 config token curl `direct-save`）。
- 记录 `guanetl delete --cascade` 删除顺序坑（数据集先删→6001；应先删 ETL）+ churn 绑定的 `NOT_FOUND` 幽灵现象。
- 给观远官方的 bug 报告追加「深度复测（2026-06-05）」段。

### Notes

- 无功能 / 无 Part 结构改动；架构图仅 bump 版本标。用户首屏版本记录保留 V3.0.4 / V3.0.3 / V3.0.2。

## [3.0.3] — 2026-06-05

### Changed

- **官方全家桶 7 → 5**：观远 2026-06-04 又发一轮，`guanexport` + `guanadmin` **退出全家桶**（从 `guanskill` 0.1.3 聚合包移除、npm 也下架）。官方现 5 件 = guancli / guanvis / guanetl / guanwf / guands。SKILL.md 路由表、frontmatter description / install bins、架构图（7→5 mini-card）全部对齐。
- **版本对齐**：guancli 1.0.31→**1.0.32**、guanvis 0.1.22→**0.1.23**、guanetl 0.1.12→**0.1.13**、guands 0.1.13→**0.1.14**、guanskill 0.1.2→0.1.3（guanwf 0.1.4 不变）。
- **新能力记入路由**：guancli `metric` **从只读转可写**（create/edit/delete 指标）；guanvis **指标卡片构建**（`metric init`）+ `publish --allow-overwrite` 覆盖前自动建迁移备份；guands `dataset alias` 改字段展示名。

### Notes

- **guanetl `edit` round-trip bug 在 0.1.13 复测仍复现**（6 节点 ETL → 空 etl.go）——0.1.13 只动 lint/create/save，未碰 edit/import 逆向链路。提交观远的报告已更新。
- 无功能 / 无 Part 结构改动；本地全家桶同步升级到 0.1.3（含卸载 guanexport/guanadmin + 清孤儿 skill 目录）。
- 用户首屏版本记录保留 V3.0.3 / V3.0.2 / V3.0.1。

## [3.0.2] — 2026-06-05

### Added

- **workshop513 实盘实测沉淀**（BI 8.2.1-hf6，全 7 个官方 skill 读写跑通）—— v3 路由全部验证正确；新增 2 条只有真跑才知道的硬边界：
  - **Part B**：`guanetl edit` 逆向在此实例 **5/5 全失败**（API direct-save / BI UI / guanetl 自己 create+save 出来的全中，生成空 `etl.go`、`-v` 无报错、紧接 `save` 有清空线上 ETL 风险）→ 改现有 ETL 继续走 Part B `guancli fetch`。最小复现已提交观远官方。
  - **Part D**：删 guanvis-published 页面唯一可行 `DELETE /api/page/<id>?force=true`（卡片内嵌 `page.cards`、`/api/card` 删报 1002、guanvis 拒覆盖空页）；删 ETL `DELETE /api/etl/<id>` 连带删输出集（先 ETL 后 ds，别用 `guanetl delete --cascade`）。

### Notes

- **无功能 / 无 Part 结构改动**——纯实测边界 + 路由验证。guanvis build→preview→publish(3.1s)/screenshot、guancli 读路径、guands calc-field 写均实测通过。
- 用户首屏版本记录保留最新 3 条（V3.0.2 / V3.0.1 / V3.0.0），V2.1.15 归 CHANGELOG。

## [3.0.1] — 2026-06-04

### Changed

- **README 架构图改绝对 URL + 新增 `docs/architecture.png`** —— `<img src>` 从相对路径 `./docs/architecture.svg` 改成 `https://raw.githubusercontent.com/maojiebc/majia-guanyuan/main/docs/architecture.png`。**根因**：相对路径只在 GitHub 仓库页解析；ClawHub / npm 包页渲染 README 但不托管仓库文件，相对路径拿不到图 → 首图整块空白。新增 PNG（Chrome headless 2x 渲染，2880×1840，CJK 走系统 PingFang SC），绝对 raw PNG 在 GitHub / ClawHub / npm 三处都渲染。
- **清掉 references 目录树的 `（V2.1.x）` 历史版本标注** —— README / README.en「📁 目录结构」段里 `…（V2.1.1）` 这类"引入版本"标注在 v3 页面上读着像残留，去掉。
- **ClawHub 14 个 tag 版本钉刷齐** —— v3.0.0 发布只带了部分 tag，`agent-skills / business-intelligence / chinese / claude-code / data-analysis / guandata-bi / metric-query / mobile-adaptation / phonelayout / rfm-analysis` 还钉在 2.1.x；3.0.1 重发带全 tag 刷到 3.0.1。
- svg / png 版本标 v3.0.0 → v3.0.1，badge / H1 / metadata.version 同步。

### Notes

- **无功能 / 无 Part 结构改动** —— 纯 registry 渲染 + 元数据补丁。催生 majia-ota-skill v0.17.0：README 引用的 visual asset 必须用**绝对 URL**（相对路径在 ClawHub / npm 不渲染）；ClawHub 页 = README 冻结/不可改，发版必带全 tag 刷版本钉。

## [3.0.0] — 2026-06-04

> **Ground-up 重构 ——「官方全家桶之上的实战增益层」重定位。** 观远官方 BI 全家桶 2026-06-03 全部公网化后，本 skill 不再"非官方起家、自造全栈 + fallback"，而是退到官方之上的增益层：标准能力一律路由官方，只留官方够不着的硬骨头。共约 **-5500 行**。

### Changed

- **定位整体重写** —— 从"非官方起家、自造全栈 + fallback" → **「官方全家桶之上的实战增益层」**。观远官方全家桶（`guancli` / `guanvis` / `guanetl` / `guanwf` / `guands` / `guanadmin`）2026-06-03 全部公网化后，标准查数 / 建卡 / ETL / 数据集 CRUD 一律路由官方，本 skill 只保留官方够不着的硬骨头。
- **Part A 整段重写为「路由层」** —— 官方全家桶 ↔ 本 skill 分工总表 + 一句话路由 + 降歧义；标准查数→`guancli`、建卡/发布/截图→`guanvis`、ETL→`guanetl`、数据流→`guanwf`、数据源/数据集→`guands`、管理员→`guanadmin`，本 skill 不再自造这些。
- **前置依赖** `@guandata/guancli@^1.0.31` → 官方聚合包 **`@guandata/guanskill`**；**认证**从 `config.json` 明文 → **`guancli auth login`**（与全家桶共用 profile，不再要 config.json）。
- **品牌字统一「马甲实战版」**（H1 / README / `manifest.json` `displayName` 等）。
- **纠正旧结论** —— "数据集上传 BI 无原生 API（`POST /api/data-source/*` 全失败）"已过时：**`guands` 已支持 `create-db` / `import` / `replace-data`**。
- **frontmatter `description` 重写** —— 改为 v3 实战增益层定位 + 触发词（932 字符，< 1024）。

### Removed

总计约 **-5500 行**（砍冗余 / 历史包袱）：

- **`scripts/guandata.py`**（2789 行自造 BI HTTP 客户端）—— **退役**。建卡→`guanvis`、取数→`guancli`、数据集 CRUD→`guands`、发布→`guanvis publish` 全有官方接手；旧实现可从 git **`v2.1.14`** tag 取回。
- **`scripts/zonedata_builder/`**（~1600 行死代码，含字节级重复嵌套副本，零引用）。
- **4 个 references** —— `guancli-commands.md`（391 行官方命令镜像，永远滞后）、`part-a-commands.md` + `part-a-cards.md`（`guandata.py` / 建卡文档，→`guanvis`）、`internal-nexus-install.md`（已被公网取代）。
- **frontmatter** `requires.config: config.json` + `install.pip httpx`（`guandata.py` 退役后无 Python 运行期依赖）。

### Notes

- **Breaking** —— `scripts/guandata.py` 退役是 breaking change（故 major **3.0.0**）；直接 `import` / 调用 `guandata.py` 的外部脚本需改用官方命令（旧实现可从 git `v2.1.14` tag 取回）。
- 用户首屏版本记录段（README / README.en / SKILL.md 末尾）按 HARD GATE 保留最新 3 条（V3.0.0 / V2.1.15 / V2.1.14），更早的归入本 CHANGELOG。
- **官方盲区护城河全部保留强化** —— Part B 整库治理判断 + 10 类引擎报错 + 双源审计 + B-17 全链路重写、Part C 既有页注入排障 + Part C-12 自定义图表 + descriptor patch 联 dataView、Part D v7 状态机绕过 + 节点化静默坑 + phoneLayout、Part E SuperApp 反向工程、AI-native ADS 方法论、餐饮 BI 公式库。

## [2.1.15] — 2026-06-04

### Added

- **官方观远 BI skill 全家桶首次公网化**（2026-06-03）—— 观远把整套 BI skill 打成聚合安装包 **`@guandata/guanskill`** 推上公网 npm：`npm i -g @guandata/guanskill` 一次拿齐 7 个命令，`guanskill install-skill` 把对应 AI skill 全装进 `~/.agents/skills/`（覆盖 Antigravity / Claude Code / OpenClaw / Codex / Gemini CLI / Copilot 等 16+ agent 环境）。
- **`SKILL.md` 新增「V2.1.15 新对齐：1.0.30 → 1.0.31 增量」子节**（1.0.31 二进制实测）：`card preview` 值格式化 + 保留 raw、`--dynamic-field` 多选覆盖（1.0.30）、`ds execute-sql` 认证默认不再发 `X-AUTH-TOKEN`（1.0.31）、`--brief` 简版资源详情提速、`install-skill` 加 WorkBuddy 路径。
- **新成员 `guanwf@0.1.4`** —— 工作流数据流（Dataflow）编辑闭环（`edit → export → save-draft → save`，源文件 `etl/etl.go` + SQL + `node_*.json`），写进「与官方全家桶的共存」路由矩阵。

### Changed

- **「与官方 guancli skill 的共存」整段重写为「与官方全家桶的共存」** —— 三件套（guancli / guanvis-skill / majia-guanyuan）升级为全家桶 7+1 路由矩阵；删除"guanvis-skill 仅内网 Nexus、其余四兄弟未确认发包"的过期描述。
- **包/命令名去 `-skill` 后缀** —— `guanvis-skill` → `guanvis`（`@guandata/guanvis@0.1.22`），SKILL.md 所有 `guanvis-skill publish/pack/upload` 命令例改 `guanvis ...`；`guanvis screenshot` 为页面服务端截图新入口（`guanexport` 的 PNG 截图已迁移至此并逐步下线）。
- **版本矩阵更新**：`guancli@1.0.31` · `guanvis@0.1.22` · `guands@0.1.13` · `guanetl@0.1.12` · `guanexport@0.1.9` · `guanadmin@0.1.6` · `guanwf@0.1.4`。
- **依赖** `@guandata/guancli` `^1.0.29` → **`^1.0.31`**（`manifest.json` + `package.json` + `SKILL.md` frontmatter / 版本行）。
- **`references/internal-nexus-install.md`** 顶部加「已被公网取代」横幅（公网 npm 现已可装，内网四步法仅留作历史 / 内网 pre-release 兜底）。
- **README / manifest / package.json** 版本徽章、架构图 alt、描述前导同步到 V2.1.15。

### Notes

- **纯生态对齐 + 文档** —— 无 Part 结构变化、无 breaking、无代码改动。本地工具链同步升级到全家桶（`guancli` 1.0.29 → 1.0.31 + 6 兄弟 + guanwf）。
- 用户首屏版本记录段（README / README.en / SKILL.md 末尾）按 HARD GATE 保留最新 3 条（V2.1.15 / V2.1.14 / V2.1.13），V2.1.12 归入本 CHANGELOG。

## [2.1.14] — 2026-05-29

### Added

- **`references/guancli-commands.md`** 补齐 guancli 1.0.25 → 1.0.29 的新命令面（参数用 1.0.29 二进制实测确认，不臆造）：
  - **`ds execute-sql`**（1.0.26）—— 对一个 / 多个数据集跑只读 SQL（含跨数据集 JOIN）：数据集名称当临时表名、中文/空格用反引号、`--inputs` / `--sql` / `--limit`、JSON/CSV/表格输出、旧版 public-api fallback。新增独立章节「数据集直查 SQL」，并在 `part-a-commands.md` 加「临时 SQL 直查」指针（与 `create-and-get` 互补：一个探查、一个留存）。
  - **`metric project [keyword]`**（1.0.27）—— 列指标主题（ID / 名称 / 备注 / 指标数），可按关键词模糊筛，先缩范围再 `metric search`。
  - **`server-version` / `bi-version`**（1.0.25）—— 查 BI 实例版本号，新增独立小节；并在 `metric query` 泛化查询段标注「泛化查询要求 BI ≥ 8.2.1，先 `server-version` 确认」。
  - **`card preview` 增强**（1.0.28 / 1.0.29）—— `--dynamic-field`（动态维度卡指定取哪个字段）、`--dynamic-param`（动态参数覆盖，仅图表卡片）、`-o/--output`（写文件，结果 >1000 行自动落文件）、`--columns` / `--precision`。
  - **工具选择决策表**新增 3 行：`ds execute-sql` / `metric project` / `server-version`。

### Changed

- **依赖** `@guandata/guancli` `^1.0.24` → **`^1.0.29`**（`manifest.json` + `SKILL.md` frontmatter / 版本行）。
- **`SKILL.md`** guancli 路由章节标题与正文版本号 `1.0.21` → `1.0.29`，新增「V2.1.14 新对齐：1.0.22 → 1.0.29 增量」子节；三件套共存表「官方 guancli」行 `1.0.21` → `1.0.29`（能力补 数据集直查 SQL / 动态字段），本 skill 行 `2.1.7` → `2.1.14`；Part B 引子 `1.0.21` → `1.0.29`。
- **`ATTRIBUTIONS.md`** guancli 版本 `1.0.21` → `1.0.29`。

### Notes

- **纯命令面对齐 + 文档补充** —— 无 Part 结构变化、无 breaking、无代码改动。本地 guancli 同步从 1.0.19 升级到 1.0.29。
- 用户首屏版本记录段（README / README.en / SKILL.md 末尾）按 HARD GATE 保留最新 3 条（V2.1.14 / V2.1.13 / V2.1.12），V2.1.11 归入本 CHANGELOG。

## [2.1.13] — 2026-05-22

### Added

- **`references/ai-native-ads-design.md`** — AI-native ADS 设计方法论完整指南
  （~340 行，9 个 §小节，majia-guanyuan **哲学层文档**，不是操作手册，是范式判断）。
  沉淀自 v2.1.12 SuperApp demo 跑完后用户的根判断：「光数据治理没用，必须按适配 AI
  的方式数据架构重搭一遍，要是在历史业务积累上做东西，估计全是阻碍」。这条心得
  不是凑出来的策略，是反复对照"新建底表一路畅通"和"历史宽表寸步难行"两种状态
  后蒸馏出来的范式判断。本文展开为可落地的方法论：

  - **§1 现象层：demo 一路畅通 vs 历史包袱寸步难行**。回头看
    `ads_会员经营任务池` 32 字段，每个字段的设计本身就是 AI-native 的：
    `推荐动作 / 推荐权益 / 推荐原因` 推荐结果预计算 + 落字符串 → LLM 直接当
    prompt 输入；`会员等级 / 人群标签 / 角色标签` 低基数中文枚举 → LLM 一眼看懂
    "沉睡 / 流失 / 活跃"；`任务优先级` P0/P1/P2 标准化标签；
    `任务生成 / 截止 / 失效时间` 全 TIMESTAMP；`门店名称` 城市+地标+编号拼成完整
    字符串 → LLM 自动用"0783 店小张"做角色扮演。**反过来历史业务积累的宽表**：
    `proc_act_type_v3 = 'P_CB_VCH'`（要查 dim_action_type 码表）/ `seg_id = 7`
    （要 LEFT JOIN dim_segment）/ `store_code = 'S00769'`（要 JOIN dim_store
    拼名字）/ `coupon_rule_json = '{"rule_type":3,...}'`（LLM 还得 parse 业务规则）
    → LLM 根本看不懂码值，prompt 里塞这些写不出"老熟客闲聊"话术。
  - **§2 本质层：两种 schema 假设的根本差异**。传统 BI 默认消费者是「写 SQL 的人」
    （可以查码表、可以 JOIN、可以 parse JSON、可以现场拼字段），AI-native ADS 默认
    消费者是「LLM + 业务方」（LLM 的"现场计算能力"远不如 SQL 引擎，**所有该问的、
    能猜的、要算的东西都要提前 ETL 进去**）。9 个维度的对比表（消费者 / 字段命名 /
    维度取值 / 复合语义 / 推荐 / 标签 / 时间 / 优先级 / 行级权限 / 主要服务）说清这
    一假设差。
  - **§3 推倒重来 ≠ 重做 ODS / DWD**：**只动 ADS 层**。业务系统不动（一线零干扰）/
    ODS 不动（合规 + 审计源头）/ DIM 不动（企业级标准码值）/ DWD 不动（按
    `restaurant-bi-formulas/08-etl-engineering-patterns.md` 的"10-CTE DWD 宽表底座"
    那套）/ ADS **整层重建**（这才是给 LLM + SuperApp 直接消费的层）。一个客户可能
    有 1 张 DWD 主宽表 + N 张 AI-native ADS（每个 AI 应用一张）。
  - **§4 七条字段约束**（每条都给具体对照 + LLM 友好性原因）：
    1. 维度全用中文枚举值（`人群标签="沉睡"` 不要 `seg_id=7`）
    2. 推荐 / 标签字段提前 ETL 算好（不让 LLM 临时拼）
    3. 复合语义直接拼好（`门店名称="上海CBD0769店"` 不要 `store_code`）
    4. 时间字段统一 `TIMESTAMP YYYY-MM-DD HH:mm:ss`（不要 epoch / 不要数字格式）
    5. 优先级 / 排序字段强约束取值（P0/P1/P2 不要 1/2/3 不要 high/mid/low）
    6. 数值字段提前算好（不让 LLM 算 ROI / 净利率 / 折扣率）
    7. 行级权限字段冗余进表（不让 LLM 推断或拼多表 JOIN）
  - **§5 完整命名公约模板**：直接给 `ads_会员经营任务池` 的字段示例（任务ID /
    任务优先级 STRING / 任务类型 STRING / 推荐动作 STRING / 预计价值 DOUBLE /
    任务生成时间 TIMESTAMP / 触达状态 STRING / 转化阶段 STRING 等），核心特征：全部
    中文字段名 + 全部字符串枚举值 + 复合字段提前拼好 + 时间统一格式 + 推荐字段是
    ETL 算法的输出。
  - **§6 客户视角的预算分配建议**：旧叙事（治理 100% / 12 个月项目周期 / 产出：删
    冗余 + 改命名 / 业务方无感知）vs 新叙事（治理 30% + 重搭 ADS 30% + AI 应用 40% /
    3 个月项目周期 / 产出：3-5 个 AI 应用上线 / 业务方天天用 / 可量化 ROI）。
    **关键判断**：**治理预算的一半挪去重搭 ADS + 上 AI 应用，产出比直接治理高一个
    数量级**——治理只清"脏数据"，重搭才换"schema 假设"。
  - **§7 与既有 Part 的关系表**：Part A 数据查询（正交）/ Part B ETL 治理（**正交补充**，
    Part B 是 ETL 操作手册"怎么写 / 怎么治"，本文是"要不要治 vs 要不要重搭"的判断）/
    Part B-17 全链路重写（**同源**：B-17 是把一条 SmartETL 链改写成 SQL 版，本文是
    战略升级版"为什么要重搭一整层 ADS"）/ Part C 自定义图表（互补）/ Part D V7 Page
    （正交）/ **Part E SuperApp 强依赖本文**（前置假设：SuperApp 能跑顺的前提是 ADS
    是 AI-native）/ `restaurant-bi-formulas` 餐饮 BI 公式实战库（**兼容**：DWD 宽表
    底座不动，新建 DWD 之上的 ADS 层）。
  - **§8 反模式 8 条**：从"enum code 落 ADS 表"、"通用宽表覆盖所有场景"、"epoch 时间
    字段"、"推荐字段让 LLM 现场算"、到 **"把 SuperApp 当目标，跳过 ADS 重搭"**
    （最严重——历史宽表喂给 LLM 出不来好结果，demo 永远做不通）。
  - **§9 何时回到这份文档**：6 种触发场景 → 跳转表。

### Changed

- **SKILL.md 路由层**新增"客户问治理 vs 重搭"路由行（不属于 Part A-E 任一，单独放
  方法论位）。`metadata.version` `2.1.12` → `2.1.13`；主标题 `V2.1.12` → `V2.1.13`；
  顶部 banner 版本字符串同步；frontmatter `description` 加 AI-native ADS 关键词组
  （AI-native ADS / 数据架构重搭 / 底表治理 vs 重搭 / AI 友好字段 / 中文枚举 /
  预算分配）。版本记录段 ≤ 3 条规则：V2.1.10 推到 CHANGELOG，保留 V2.1.13 /
  V2.1.12 / V2.1.11。
- **README.md / README.en.md** Skill Version badge `v2.1.12` → `v2.1.13`；架构图 alt
  `v2.1.12 功能图` → `v2.1.13 功能图` 把 AI-native ADS 方法论写进去（哲学层文档：
  客户上 LLM/SuperApp 前判断治理 vs 重搭、ODS/DIM/DWD 不动 ADS 重建、7 条字段约束、
  预算分配 30+30+40）。"📋 版本记录" / "📋 Version History" 段加 V2.1.13 entry +
  删 V2.1.10（≤ 3 条规则）。
- **`package.json` / `manifest.json`** version `2.1.12` → `2.1.13`；description 顶部
  加 V2.1.13 一句话短摘要 + 整体能力描述从 "Six capabilities" 改为 "Six capabilities
  + philosophy doc"。

### Zero changes

- 已有 `references/` 一行未改（除了新增 ai-native-ads-design.md 自身）
- 已有 `templates/` / `scripts/` 一行未改
- 命令面 / 依赖版本（`@guandata/guancli@^1.0.24`）一行未改
- 既有 Part A/B/C/D/E 章节一行未改

### Rationale

patch bump 2.1.12 → 2.1.13 —— 新增的是 **哲学层方法论文档**（不是新脚本 / 不是新命令
/ 不是新依赖），属于 "docs + 知识沉淀" 范畴。沿用 v2.1.9 / v2.1.10 / v2.1.12 同类
"新增 reference 文档"都用 patch 的惯例。

这条心得的特殊之处在于**它不是 Part 而是横切层**——不像 Part A-E 各自管一类操作，
本文是给 Part E（SuperApp）和 restaurant-bi-formulas（ETL 工程范式）做**前置判断**
的：客户值不值得做 SuperApp / 做之前要不要先重搭 ADS / 怎么跟客户算预算账。所以在
Part 选择表里单独放一行，不归到任何已有 Part 下。

## [2.1.12] — 2026-05-22

### Added

- **`references/part-e-superapp-pipeline.md`** — SuperApp 开放应用开发流水线完整指南
  （~620 行，18 个 §小节）。沉淀自同一天在 workshop513 域（`https://app.guandata.com`）
  上从零跑通一个完整 SuperApp demo「会员经营任务池 OS」的多轮反向工程：
  - **§1-4 SuperApp 定位 + 三 API + guancli app 命令实测**：`open-apps` 是后端实体名，
    URL 模式 `/<bi-host>/open-apps/<appId>/`，必须 SPA，复用 BI 同源 `/api`、`/static`、
    cookie，发布需管理员权限。关键坑：**`guancli app publish` CLI 不读 `.env` 的
    `VITE_APP_ID`**（只对脚手架自带 `/publish` UI 生效），不传 `--app-id` 默认走 create
    新建一个 app —— 我这次第一次踩到，平台上多了一条占位 app 才发现。
  - **§5 数据集异步预览三步链路**：`previewDatasetDataWithFilterAsync(dsId, {limit})`
    拿 taskId → `getTaskStatus(taskId)` 轮询直到 `FINISHED`（`result.response.value` 双层
    嵌套拿 fileName）→ `readDatasetPreviewFile({taskId, fileName})` 拿
    `columns: BIField[] + preview: string[][]`。**`columns` 用 `col.name` 索引**而非
    `col.fdId` / `col.title`。
  - **§6 BI 表单建表反向工程**（脚手架 `bi-services/form.ts` 完全没暴露建表 API）：
    实测尝试 `/form/create` / `/folder/create-form` / `/forms` / `/api/directory/FORM` 等
    8 个候选端点全部 404 / 405 / 500，最终找到 **`POST /survey-engine/api/form/add`**
    是真正的建表入口。Body 必填 `settings: {}` 否则 NPE on `Form.getSettings()`；
    字段 `fdId` 后端重写为 `a_xxx-yyyy-...` 38 字符（传什么都被覆盖）；字段 `keyId`
    开发者控制但 DB 是 **varchar(20)**（UUID 36 字符爆 `PSQLException: value too long for
    type character varying(20)`），应该用 `task_id` / `member_id` 这种语义化短串；
    **查询返回行按 `fdId` 索引**而非 keyId/name，代码需要先 `getFormDetail` 缓存
    `keyId → fdId` 映射；字段值可能裸字符串也可能数组要兼容；删除数据 API 报
    `NPE on submitterEditable`（建表 settings 字段不全），是个遗留坑下次建表得补。
  - **§7 BI 的 LLM 中转两个 JSON 校验 bug**：
    - `/api/llm-config/list` 返回**裸数组**（不是 BIUniversalJsonResponse 包装），脚手架
      `listAvailableLLMServices()` 默认走 `unwrapBIResponse` 拿 `data.response` 得到
      undefined，调用方 `configs[0]` 触发 TypeError 被 catch 吞，前端误以为"未配置 LLM"。
    - `/api/llm/chat/completions` **stream=true 报 `NOT_JSON_RES`**（期望 JSON 但 LLM
      返回 SSE），**stream=false 报 `ILLEGAL_JSON_RES` 但完整 LLM 响应被塞在
      `error_message` 字段**：`"非法的JSON结构: {\"choices\":[{...}]}"`。
    - **三路径解析模板**：Path 1 `json.response.choices[0].message.content` (BI 标准包装) /
      Path 2 `json.choices[0].message.content` (BI pass-through) / Path 3 从
      `error_message` 用正则 `^非法的JSON结构:\s*({[\s\S]+})$` 抠 JSON.parse
      （实测命中这条）。
    - 拿不到真流式 → **客户端模拟流式**：按字符切片 + `setTimeout 30ms tick`（60 步走完），
      视觉上有"AI 正在打字"效果。
    - **prompt 模板**针对餐饮触达话术（claude-opus-4-6 实测命中率高，自动用门店编号做
      角色扮演 + 自然语气 + 时间锚点，避开"您好""尊敬的会员"营销腔）。
  - **§8 脚手架 `core/request.ts` 的 `get` / `getJSON` 陷阱**：默认 `responseType: 'auto'` +
    `validateStatus: 200-299`，但 SuperApp **生产域**里 cookie 透传不稳（实测 `get()`
    调 `/api/llm-config/list` 失败，curl 直接打能正常拿数组）。**稳妥做法**：BI 内部 API
    用原生 `fetch(url, { credentials: 'include' })`。`fetchFromLLMChat` 用
    `responseType: 'response'` 拿原始 Response 绕过 unwrap 是对的。
  - **§9-13 路由 / dev vs 生产 URL / 设计纪律 / ESLint / 部署细节**：`<base href>` 自动
    注入（`/open-apps/<appId>/`），`BrowserRouter basename` 自动适配；dev 走
    `dev-proxy.mjs` 转发 `VITE_BI_HOST`、生产走 `detectBIBaseRouteUrl(pathname)`；
    设计纪律沿用 `docs/design/DESIGN-workbench-light.md`（单数 ≤ 40px / 圆角 ≤ 8px /
    三层 token / 禁紫蓝渐变 / `npm run design:lint` 机械自检）；ESLint 单文件 ≤ 400 行 /
    单函数复杂度 ≤ 10。
  - **§14 SuperApp vs Page 边界决策树**：只是"看数据"用 Page；需要"写回 / 触发动作 /
    嵌入 LLM"任一动作类需求才走 SuperApp。反面案例：把 SuperApp 当"换皮 Page" —— 工程
    成本高 10×，无价值增量。
  - **§15 实战案例数据全集**：appId `ve2f78b92e329450e95549ff` / 数据底座
    `ads_会员经营任务池` (dsId `nda316bda403346669b3fa1d`, 50000 行 / 32 字段) / 写回表
    `form_任务执行记录` (fmId `a_5ab553-4754-4d89-a7f2-7d7ab38f27fa`, 8 字段) / LLM
    claude-opus-4-6 (llmConfigId `u7c1aaf61fc6d40f1ab6f332`) / 包大小 172 KB JS /
    14 KB CSS（gzip 57 + 3.5 KB）。
  - **§16 反模式表**（8 条）：从 "把 SuperApp 当换皮 Page"、"用 MPA"、"用 UUID 36 字符
    做 keyId"、到 "把执行历史存 localStorage" —— 每条都对应一个替代方案。
  - **§17 工程目录参考结构** + **§18 何时回查表**：12 种触发场景 → 对应 §小节快速跳转。

### Changed

- **SKILL.md 路由层**新增 Part E 入口行（Part 选择表 + References 目录）。`metadata.version`
  `2.1.11` → `2.1.12`；主标题 `V2.1.11` → `V2.1.12`；frontmatter `description` 加
  SuperApp 关键词组（控制在 1024 字符内通过 skills-ref validate）。版本记录段 ≤ 3 条
  规则：V2.1.9 推到 CHANGELOG，保留 V2.1.12 / V2.1.11 / V2.1.10。
- **README.md / README.en.md** Skill Version badge `v2.1.11` → `v2.1.12`；架构图 alt
  `v2.1.11 功能图` → `v2.1.12 功能图` 把 Part E 写进去（注意 svg 本身没重画，alt 同步即可
  —— 这次只是 ota-skill HARD GATE 的 alt 同步要求，下次有时间再重画）。
  "📋 版本记录" / "📋 Version History" 段加 V2.1.12 entry + 删 V2.1.9（≤ 3 条规则）。
- **`package.json` / `manifest.json`** version `2.1.11` → `2.1.12`；description 顶部加
  V2.1.12 一句话短摘要 + 把整体能力从 "Five capabilities" 改为 "Six capabilities"
  （Part A/B/C/C-12/D + Part E）。

### Zero changes

- 已有 `references/` 一行未改（除了新增 Part E 文档自身）
- 已有 `templates/` / `scripts/` 一行未改
- 命令面 / 依赖版本（`@guandata/guancli@^1.0.24`）一行未改

### Rationale

patch bump 2.1.11 → 2.1.12 —— 虽然新增了完整一个 Part 的 reference 文档（620 行 + 18 个
小节 + 6 个反向工程发现 + 实战案例完整数据集），但**未引入新脚本 / 未改命令面 / 未升
依赖**，属于 "docs + 知识沉淀" 范畴。沿用 v2.1.10 / v2.1.9 / v2.1.8 同类"新增 reference
文档"都用 patch 的惯例。

## [2.1.11] — 2026-05-22

### Changed

- **首次落地 ota-skill v0.14.0 Step 5.5（README/SKILL.md 用户首屏 HARD GATE）**。
  v2.1.10 发布时 README 堆了 V2.1.10/.9/.8/.7/.6/.5/.4/.3/.2/.1/.0 一长串 11 条
  版本记录，翻不到底；README 顶部架构图 alt 还标着 "v2.1.3 功能图" 实际是 v2.1.10。
  这两类隐患在 ota-skill v0.14.0 升级为 HARD GATE 后，这里执行首次落地：

  1. **版本记录段截断到最新 3 条 entry**：
     - `README.md` "## 📋 版本记录" 段 V2.1.10..V2.1.0 共 11 条 → 留 V2.1.11/V2.1.10/V2.1.9 共 3 条
     - `README.en.md` "## 📋 Version History" 同样裁剪
     - `SKILL.md` 末尾 "## 📋 版本记录" 同样裁剪
     - 三个文件都保留段末 "完整变更历史见 CHANGELOG.md / GitHub Releases" wrap-up
     - CHANGELOG.md（本文件）**不动**，继续承担完整 keep-a-changelog 历史的角色

  2. **架构图 alt 文字同步到 v2.1.11**：
     - `README.md` 顶部 `<img src="./docs/architecture.svg" alt="majia-guanyuan v2.1.3 功能图..."/>` → 改成 v2.1.11，把 Part D（V7 发布流水线 + customChart autoBootstrap + chip toolbar + 移动端 phoneLayout ZIP inject）+ 餐饮 BI 公式实战库都写进 alt 文字
     - `README.en.md` 同样
     - **注意**：本次只改 alt 文字，没重新生成 svg/png 内容（svg 上还画着 v2.1.3 时代的"三块拼图"+ Part C-12 NEW 高亮，未反映后续 V2.1.5 餐饮库 / V2.1.6-V2.1.10 Part D 五段新增能力）。重画 svg 留给下一次有时间时做。

  3. **所有 version 字符串对齐**：
     - `README.md` / `README.en.md` Skill Version badge `v2.1.10-blue` → `v2.1.11-blue`
     - `SKILL.md` 主标题 `（V2.1.10）` → `（V2.1.11）`
     - `SKILL.md` 末尾"版本"字符串 `V2.1.10（2026-05-21）` → `V2.1.11（2026-05-22）`
     - `SKILL.md` `metadata.version: "2.1.10"` → `"2.1.11"`
     - `manifest.json` + `package.json` version → 2.1.11，description 顶部加 V2.1.11 一句话短摘要

  4. **新增 V2.1.11 entry** 写进 README.md / README.en.md / SKILL.md 末尾的版本记录段，保持 ≤ 3 条规则下三个文件全部以 V2.1.11/V2.1.10/V2.1.9 收尾。

### Zero changes

- `references/` 一行未改
- `templates/` / `scripts/` 一行未改
- 命令面 / 依赖版本 一行未改

纯文档整理 + 工程治理 patch — patch bump 2.1.10 → 2.1.11 合规。

## [2.1.10] — 2026-05-21

### Added

- **`references/v7-page-card-publish-pipeline.md` §16 移动端 phoneLayout 完整指南 + v7 草稿 save API 死路**
  —— 来自同一天给 9 个 demo 看板（01-高层经营驾驶舱 / 02-会员私域驾驶舱 /
  03-会员经营任务池 / 04-门店每日指挥台 / 05-活动权益复盘 / 06-体验风险专题 /
  07-单店利润健康 / 08-加盟商单店报告 / 09-总览-ECharts 重构）做移动端适配的
  30+ 轮 API 探索结果。9 节 ~330 行。
  - **§16.1 v7 BI 草稿/发布机制画像** —— `/page/<pgId>/edit` URL 自动跳
    `/page/<pgId>_draft/edit`，BI 后端创建草稿，所有 cdId 重新生成临时 ID
    (`r...` / `h...` / `n...`)；用户在编辑器里拖动 / 改样式走**非 REST 通道**
    (WebSocket 或 Redux 内部 batch)；点"发布"调 `POST /api/page/<pgId>/release`
    草稿状态发布到正式，cdId 重映射后草稿被销毁。
  - **§16.2 草稿 save API 是死路（8 个候选实测全 stub / 404）** —— 完整探测表：
    `/save` 200 但 GET 回来字段不变（stub）/ `/saveMeta` 404 / `/save-meta` 404 /
    `/update` 404 / `/draft/save` 404 / `/api/v2/.../save` 500 / `/api/page/save` 500 /
    `/phoneLayout` 500 / `PUT /phoneLayout` 404 / `PUT /<dpg>` body `{meta:{...}}` 404；
    body 格式排除：`{meta:{...}}` / 整 page 对象 / `{page:{...}}` / `{pgId,meta}` /
    `{meta,version}` 全部失败。**chrome network panel 抓 BI 编辑器"发布"按钮**
    只调一个 `POST /api/page/<pgId>/release`，确认 save 在拖动那一瞬间通过
    非 REST 通道完成。结论：放弃草稿 save 走 §16.3。
  - **§16.3 唯一可行路径：guanvis-skill pack → Python 注入 → upload** ——
    `guanvis-skill upload` 走 transfer API（`/api/manual/template/transfer` +
    `needIdMapping=false`）**直接覆盖发布版 meta** 不经过草稿。ZIP 结构：
    `PK-<uuid>/descriptor.json` 含 resource 数组（cards + page）+ `meta.json`
    包元数据。**关键坑：`page.meta` 必须是 JSON 字符串**不是 object，第一次
    把 inner meta 当 object 写回报 `error.expected.jsstring`；必须
    `json.dumps(inner, ensure_ascii=False)` 回字符串再 zip。
  - **§16.4 phoneLayout 数据结构标准（五字段）** ——
    `layoutSetting` (col:6, rowHeight:14, mobileHeightUnit:60) +
    `layout` (每项 `i/w/h/x/y/minW/minH/moved/static/isDraggable/isResizable`) +
    `layoutItemMap` (selector 必须包在 `group_AUTO_PHONE` 容器里, `cdIds:[selCd]`) +
    `tabMap: {}` + `mobileAnchorCds: []`。高度换算：customChart 像素 = `h × 14 + 12`，
    h=15 默认 222px 装不下 4 KPI + 4 图表；h=40 推荐 572px 完整呈现；h=50+ 适合
    长看板。selector group h=3 是输入框 + label 最小高度。
  - **§16.5 CSS @media 移动端响应式模板（9 看板验证版）** —— 768px 断点：
    KPI / grid-2 / grid-3 全 `grid-template-columns: 1fr 1fr !important` (4→2)，
    `.kpi-value` 28px → 18px，`.chip-toolbar` 自动换行，`.chart-body` 高度统一
    200/160/180/240px。480px 断点：grid-2 → 1 col。**两个关键 fix**：
    (a) `html, body { height: auto !important; overflow-y: auto !important }`
    解锁 PC 端 height:100% 锁死的手机 iframe 滚动；
    (b) `#dash-root` 加 `-webkit-overflow-scrolling: touch` iOS Safari 惯性滚动。
  - **§16.6 实战脚本** —— `inject_phone_layout.py` 完整实现（解 ZIP → 自动检测
    selector cdType=6 → 保留主卡片 cdId → 字符串化 meta → 重新打包）；批量 9 看板
    shell 模板 `for d in 01-* ... 09-*; do pack → inject → upload; done`。
  - **§16.7 副作用提示** —— ZIP upload 绕过草稿直接覆盖发布版，用户之前手动
    拖过的草稿状态会被废；想保留用户值就先 GET 现有 `phoneLayout.layout[].h`
    再传脚本。下次进编辑器 BI 会基于新发布版重新生成草稿。
  - **§16.8 何时用 ZIP inject / 何时用编辑器拖** —— 单看板 ad-hoc 5 秒拖；
    批量 ≥ 3 个 / DSL 升级前 / guanvis-skill page DSL 还不原生支持 phoneLayout
    时走 ZIP inject；复杂混合布局（多张普通卡 + customChart 各自高度不同）
    脚本不处理（只处理"单 customChart + 0~1 selector"），编辑器拖。
  - **§16.9 验证 / 排查 checklist** —— `guancli fetch GET /api/page/<pgId>`
    看 `meta.phoneLayout.layout` 一行 Python 提取；浏览器
    `?pageRenderType=phoneView` 直接看渲染；常见错误对应表（5 类症状 → 根因 → 解）。

- **`scripts/inject_phone_layout.py`** —— §16.6 的脚本本体直接进 skill scripts/，
  用户可以 `cp ~/.agents/skills/majia-guanyuan/scripts/inject_phone_layout.py .`
  直接用，不用再从 markdown 里复制。CLI：`python3 inject_phone_layout.py
  <input.zip> <output.zip> <chart_h>`。

### Changed

- **`SKILL.md` frontmatter `description` 加入 V2.1.10 关键触发词** —— Part D
  描述追加"移动端 phoneLayout ZIP inject"，触发词集合增加：移动端适配 /
  phoneView / phoneLayout / mobileHeightUnit / _draft 草稿 save API 失败 /
  error.expected.jsstring / ZIP 注入 phoneLayout / transfer API 覆盖发布版。

- **`SKILL.md` 主标题 `# 观远 BI · 马甲专版（V2.1.9）` → `（V2.1.10）`** —— 版本同步。

- **`SKILL.md` 末尾版本字符串 `V2.1.7` → `V2.1.10`、`metadata.version 2.1.9 → 2.1.10`** ——
  V2.1.7/V2.1.8/V2.1.9 的末尾版本字符串遗漏未升，这次一并修复。

- **`SKILL.md` references 表行数 `~340` → `~1120`** —— v7-page-card-publish-pipeline.md
  从 V2.1.6 的 12 节扩到现在的 16 节，行数翻三倍；触发关键词扩到 V2.1.8/V2.1.9/V2.1.10
  全覆盖。

- **`SKILL.md` Part D `📖 完整 13 节` → `完整 16 节`** —— 同步章节数。

- **`SKILL.md` 版本记录段补齐 V2.1.8 / V2.1.9 entry** —— 之前 SKILL.md 跳过了
  这两版（CHANGELOG.md 是齐的），现在 SKILL.md 末尾"版本记录"段把 V2.1.8/V2.1.9
  也补上，和 CHANGELOG.md 对齐。

- **`manifest.json` + `package.json` version `2.1.9` → `2.1.10`** + description
  重写覆盖 V2.1.10 §16 / V2.1.9 §15 / V2.1.8 §14 全部新增能力。

## [2.1.9] — 2026-05-21

### Added

- **`references/v7-page-card-publish-pipeline.md` §15 customChart 三大坑 + autoBootstrap + chip toolbar 兜底**
  —— 来自同一天把 8 个 HTML SDK customChart 看板 + selector 联动调通的实战。
  v7 BI 实例上 HTML customChart 有三个嵌套坑，每一个单独都让 demo 演示当场卡死。
  - **§15.1 BI 不自动调 `renderChart`** —— iframe 加载完成、`renderChart` 已定义、
    单 dataView fetch 都能拿到数据，但根 div 永远显示"看板加载中..."。同一份代码
    03-tasks 能跑、07-profit-health 不能跑。BI 内部状态机 race condition，自身
    无重试。唯一兜底：iframe 顶部加 `autoBootstrap`，5s 后若仍"加载中"则主动
    fetch `POST /api/card/<customChartId>/data` 拿全部 viewData 手动喂 `renderChart`。
    含完整代码模板（fetch + credentials + parent.location.origin 拼绝对 URL）。
  - **§15.2 selector 联动 customChart 失败** —— autoBootstrap 让看板渲染了，
    但顶部 selector 选店型不联动。三个根因连环：(1) autoBootstrap fetch 绕过
    BI redux dispatch，server 无法关联 selector state；(2) **实测 7 种 body
    filter 格式 BI 全不认**（`filters` / `globalFilters` / `filterConditions` /
    `selectorFilters` / `cardFilters` / `whereSegments` / `extraFilters`），
    `/api/card/<cdId>/data` 不接受任何 body filter；(3) `window.PAGE_DATA_SDK`
    构造器存在并暴露 `getCardData` / `updateSelectorValue` / `scopeEventEmitter`，
    但 `.initPage()` 卡在 `Cannot read properties of undefined (reading 'pgId')`，
    iframe 内外、React fiber 都找不到现成 SDK 实例。
  - **§15.3 终极兜底 chip toolbar 模式（强烈推荐）** —— 抛弃 BI selector 改在
    customChart 内部加 chip toolbar + JS 侧 filter，完全在 iframe 内闭环。三步：
    每个 dataView 加 `addRow(f("门店类型"))` → JS 顶部加 `ALL_TYPES + activeType` state
    和 `changeType()` re-render → CSS 加 `.chip` / `.chip.active` 渐变样式。实测
    07 单店利润健康：点"写字楼店" KPI 1.15 亿 → 2463.9 万、严重亏损 378 → 0
    instant 刷新，无需点查询/F5。
  - **§15.4 何时用 selector / 何时用 chip toolbar** —— customChart 多 dataView
    复杂看板强烈推荐 chip toolbar；维度基数 ≤ 10 的离散筛选（店型/区域/品牌）
    chip 点击 UX 优于下拉；> 20 基数 / 数值范围 / 日期保留 BI selector。
  - **§15.5 排查 checklist** —— iframe 内 / 父页 两段验证代码片段。

### Changed

- **`SKILL.md` frontmatter `description` 加入 V2.1.9 关键触发词** —— Part D
  描述追加"customChart 渲染/联动三大坑 + chip toolbar 兜底"，触发词集合增加：
  customChart 看板加载中 / renderChart 不调 / autoBootstrap / PAGE_DATA_SDK /
  selector 联动失败 / chip toolbar。

- **`SKILL.md` 主标题 `# 观远 BI · 马甲专版（V2.1.8）` → `（V2.1.9）`** —— 版本同步。

## [2.1.8] — 2026-05-21

### Added

- **`references/v7-page-card-publish-pipeline.md` 新增 §14 SmartETL 节点化两大静默坑**
  —— 来自同一天演示项目把 6 个 ETL 从"全 SQL 三节点版"改成"花式 SmartETL 节点链
  版"实战。把 SQL 三节点拆成 8-17 个节点（INPUT / FILTER_ROWS / CALCULATOR /
  GROUP_BY / JOIN_DATA / SQL_SCRIPT / OUTPUT）时，踩到两个**永远不会出错误日志**
  的静默坑——save 返回 success，execute FINISHED，但数据全错（COUNT_DISTINCT
  字段变成 ID 字符串、JOIN 行数从 10 万爆到 900 万）。这是 demo 演示前一定要查的
  最致命的坑。
  - **§14.1 GROUP_BY 节点不支持 STRING 字段的 COUNT / COUNT_DISTINCT** ——
    BI 把 `aggrType: "COUNT_DISTINCT"` **静默改成 `aggrType: "NUL"`**，等于
    没聚合，输出取了原字段第一个值。修复策略 A：业务唯一字段（订单ID）→
    前置 CALC 派生 1 + GROUP_BY SUM；策略 B：真去重（会员ID）→ **两层
    GROUP_BY 模拟去重**（第一层把粒度细化到去重字段，第二层 SUM 派生 1）；
    策略 C：SQL_SCRIPT 旁路 + JOIN（注意 §14.2 多谓词坑）。
  - **§14.2 JOIN_DATA 节点不支持多谓词** —— `predicates` 数组虽然能传 N 个，
    但 BI 执行时**只用 `predicates[0]`**，第二个及之后全部忽略 → 笛卡尔积爆炸。
    operator=EQ 加了无效，拆 columnFuses 被拒收。唯一修复：**用 SQL_SCRIPT
    替代多键 JOIN**。单键 JOIN 仍走 JOIN_DATA 节点。同时附 FULL_OUTER joinType
    也会被静默吞掉的坑（actions 数量比发出去的少 1 → 下游 `key not found`）。
  - **§14.3 SmartETL builder 函数库参考实现** —— `smart_etl_builder.py` 的
    `node_group_by` / `node_join` 工厂函数文档注释里固定写两个坑的提示，
    aggrType=COUNT/COUNT_DISTINCT 自动把 fdType 改成 LONG，避免 BI 直接拒收。
  - **§14.4 6 个 SmartETL 标杆实战节点链** —— 演示沉淀的 6 个 ETL（10/10/10/8/8/17
    节点）对应的节点链缩写表 + 关键技巧，含命名规范（ETL 名末尾加
    `(N节点·F+C+G+S+J)` 后缀方便和 SQL 三节点版区分）。
  - **§14.5 排查 checklist** —— 5 条 demo 演示前必跑的 `guancli` 自检命令，
    覆盖行数验证 / 预览前 5 行 / 反查 aggrType=NUL / 检查 predicates 数量 /
    比对 actions 数量。

### Changed

- **`SKILL.md` frontmatter `description` 加入 V2.1.8 关键触发词** —— 在 Part D
  描述前缀加入"SmartETL 节点化两大静默坑"，触发词集合增加：SmartETL 节点化 /
  COUNT_DISTINCT 输出空 / aggrType NUL / JOIN 多谓词笛卡尔积 / FULL_OUTER 被吞 /
  两层 GROUP_BY 模拟去重。保证用户撞到这些字面 token 时能正确路由到本 skill。

- **`SKILL.md` 主标题 `# 观远 BI · 马甲专版（V2.1.7）` → `（V2.1.8）`** ——
  版本号同步。

## [2.1.7] — 2026-05-21

### Changed

- **`SKILL.md` frontmatter `description` 大幅扩展** —— 加入 V2.1.6 的 Part D 触发关键词
  和 V2.1.5 的餐饮 BI 公式库触发关键词，把"用户撞到这些场景才触发本 skill"的关键
  字面 token 写进描述里。这是这版最重要的改动：trigger 用的是 frontmatter
  description，原描述只列了 Part A/B/C，Part D（v7 BI / `60004` 草稿 / guanvis-skill /
  CSV 三态 / Spark CTE 中文别名 / `1012` 同名文件）和餐饮库（复购率 / 客单价 / RFM /
  DWD 宽表 / 财务双源对账 / AC / ADS / Comp）的所有用户语料**根本不会路由进来**。
  这次的描述把 5 大能力按"业务标签 + 报错字面量 + 工具关键词"三类全列了进来。

- **`SKILL.md` 新增 `# 🆎 Part D` stub section**（紧跟 Part C C-12 后、References 目录前）——
  原先 Part D 只在主路由表第 44 行出现一个表格项，主文里没有自己的章节，跟
  Part A/B/C 三大块在结构上不对称（即使 Part C-12 这种 reference-only 节也写了
  ~15 行 stub）。这次按 Part C-12 同款模板补齐：触发场景 7 条枚举 / 架构与硬规则 /
  两条"不能跳的硬约束" / 入口指向 `references/v7-page-card-publish-pipeline.md`。
  Progressive disclosure 不变，主文增 ~28 行换 Part D 在 routing/分流上的正式
  地位。

- **三处 V2.1.6 残留版本号修正** ——
  ① `SKILL.md` 主标题 `# 观远 BI · 马甲专版（V2.1.5）` → `（V2.1.7）`，发布
  V2.1.6 时漏改；
  ② `SKILL.md` frontmatter `metadata.openclaw.install` 的 npm 约束 `@guandata/guancli@^1.0.21`
  → `^1.0.24`，对齐 `manifest.json` 和 V2.1.6 body 段 `版本：V2.1.6 ... 依赖：@guandata/guancli@^1.0.24`
  的事实；
  ③ `SKILL.md` "三件套角色互补"表 `majia-guanyuan` 行版本 `2.1.5` → `2.1.7`，
  同时把"主要角色"列加上"V7 发布流水线"，"何时触发"列追加 V2.1.6 一行能力摘要。

- **`SKILL.md` 版本头** `V2.1.6（2026-05-21）` → `V2.1.7（2026-05-21）`，"V2.1.6 新增"
  字样保留为历史注解（"V2.1.6 起"）。

### Updated

- `manifest.json` `version: "2.1.6"` → `"2.1.7"`；`description` 开头把"V2.1.7 是 routing/triggering refresh"
  写明，把这次的具体变更（描述扩展 / Part D stub / 三处版本字符串校对）列出来。
- `package.json` `version: "2.1.6"` → `"2.1.7"`；`description` 重排为 "5 大能力 + V2.1.7 是 routing
  refresh + V2.1.6/V2.1.5 历史摘要"，结构更清晰，npm 详情页可读。
- `README.md` / `README.en.md` 顶部版本记录补 V2.1.7 entry。

### Notes

- **零 references / templates 新文件 / 零 SKILL.md 命令面改动** —— V2.1.7 是 docs-only
  refresh，重点是让 Skill 在用户问"v7 BI 看板被 60004 卡住"、"散客订单算成 100%
  会员订单"、"Spark `WITH 订单汇总 AS` 报错"、"复购率怎么算"、"AC 老店怎么定义"
  这类问题时能正确触发——之前 description 没列这些关键词，trigger 命中率
  低；这次补全后命中率应明显提升。
- **零 breaking change** —— 所有命令面、Part A/B/C/D 主体内容、依赖约束 都保持
  V2.1.6 状态。老用户 `git pull` / `npm i @supermajia/majia-guanyuan@latest` / ClawHub
  一键升级即可。

### Why this is its own version

`@supermajia/majia-guanyuan@2.1.6` 已发布到 npm，registry 拒绝同版本号重发。
本次是 trigger 路由层强化（description 扩描 + Part D stub），按 V2.1.x 既有节奏走
PATCH bump 即可。和 V2.1.4 / V2.1.5 同款 docs-only 模式。

## [2.1.6] — 2026-05-21

### Added

- **`references/v7-page-card-publish-pipeline.md`：V7 Page/Card 发布流水线 + 三态硬规则** ——
  全新一篇 ~340 行 reference，沉淀自 2026-05-20/21 一次"连锁咖啡 BI 演示拍摄录制"全流程实战
  （90 天 / 1200 门店 / 80K 会员 / 20 张表 / 17 个 ETL / 6 个 HTML 应用化看板）的 12 大踩坑：

  - **§1 v7 BI 草稿/发布机制是最大盲区** — 直接 `POST /api/page` + `POST /api/card` + `PUT /api/page/<draft>`
    在 v7 实例上**全部废**（`60004 此操作只能在草稿页面执行`、draft cdId ≠ published cdId 不映射到 published）。
    **银弹是 `guancli ≥ 1.0.24` 自带 `guanvis-skill`** 公网分发，`guancli install-skill` 一键装，
    `guanvis-skill publish .` 30 秒发布整个 page + custom chart + dataView。手撸 API 路径被官方废弃。
  - **§2 HTML 应用化看板 SDK 最小骨架** — 4 文件（schema.js / card_01_html.js / page.js / charts/dashboard.{html,css,js}）+
    `createCustomChart().setSubType(CustomChartSubType.SDK).loadContent("charts/dashboard").addDataView(dv)` DSL。
  - **§3 CSV 三态判断硬规则**（v2 § 12.5 落地标准） — 散客订单 `会员ID` 是空字符串 `""` 而非 NULL，
    `IS NOT NULL` 把所有订单算成会员订单使北极星 #1 "会员销售占比" = 100% 假数据。
    必须 `(会员ID IS NOT NULL AND 会员ID <> '')`。**但日期/数字字段不能 `<> ''`**（Spark 严格类型）。
  - **§4 Spark SQL 4 个硬限制** — CTE 别名必须英文（`WITH 订单汇总 AS` 报 `PARSE_SYNTAX_ERROR Syntax error at or near '订'`）；
    Window function 不能嵌套在 aggregate function；`<> NULL` 永远 unknown；
    `WHERE 日期 < '今天'` 字符串字面量永远不匹配。
  - **§5 ETL Update 模式 OUTPUT_DATASET 必须带 dsId** — 否则 `1012 输出数据集目录中存在同名文件，请修改`。
    reapply 脚本里要自动用 `guancli ds search <output_name>` 查现有 dsId 注入。
  - **§6 数据集上传 BI 无原生 API** — `POST /api/data-source/*` 全失败（OPTIONS 只允许 GET/HEAD/DELETE），
    Claude in Chrome `file_upload` 10MB 限制也走不通。最终方案：BI UI 手动上传（30-45 分钟）。
  - **§7 pandas to_csv 比 to_excel 快 50×** — 50 店 / 90 天 / 45 万订单，openpyxl 写 4-5 分钟，CSV 写 2-3 秒。
    行数 > 5 万自动转 CSV，向量化（`np.repeat + np.bincount`）比 `dict.append + DataFrame()` 快 30 倍。
  - **§8 JOIN 键全局统一命名** — `campaign_id` 在 dim 里叫 "活动ID" 在 fact 里叫 "关联活动ID" 会让 ETL JOIN 写两套，
    必须 `COL_MAP` 里统一（活动ID / 订单ID / 会员ID 全表同名）。
  - **§9 奶白主题 #faf7f2 + 暖蓝 #2563eb** — 业务用户对深色主题（`#0f172a` 等）有强抵触，默认走奶白。
    ECharts 不要用 `dark` 主题。
  - **§10 端到端时间预算** — 完整 demo 真实耗时 5-7 小时（数据生成 2 min / 上传 30-45 min /
    ETL 写入执行 15-25 min / **看板 3-4 h 写代码占大头**），guanvis-skill 把"看板创建"从 2-3 小时探索压到 30 秒发布。
  - **§11 12 类反模式与硬约束总表**
  - **§12 完整 demo 工程目录参考结构**（scripts/ + etl_payloads/ + dashboards-v3/ 6 子目录）
  - **§13 与 Part C-12 的关系** — Part C-12 讲"已有 page+card 后如何写 HTML 内容 + selector descriptor patch"，
    本文件讲"从零到 6 个看板上线"端到端流程。

- **`SKILL.md` 主路由表新增 Part D 入口**，触发关键词：
  - "v7 BI 实例上端到端搭多个 HTML 应用看板"
  - "手撸 POST /api/page+/api/card 被 60004 此操作只能在草稿页面执行 卡住"
  - "CSV 散客 会员ID IS NOT NULL 算出 100% 假指标"
  - "Spark WITH 中文别名 报 PARSE_SYNTAX_ERROR"
  - "ETL update 报 1012 输出数据集目录中存在同名文件"

- **📚 References 目录新增 `v7-page-card-publish-pipeline.md` 条目**

### Changed

- **frontmatter** `version: "2.1.5"` → `"2.1.6"`
- **manifest.json** `version: "2.1.5"` → `"2.1.6"`，`description` 扩展到 5 大能力（新增 Part D）
- **依赖版本升级** `@guandata/guancli@^1.0.21` → `@guandata/guancli@^1.0.24`
  （1.0.24 自带 `guanvis-skill` 公网分发，`guancli install-skill` 一键装到 `~/.agents/skills/`，无需再走内网 Nexus 私服）
- **README 介绍升级提示** `V2.1` 段落补提 `1.0.24` 自带分发新事实（V2.1 时还是内网 Nexus）

### Compatibility

- 纯 docs + 路由表增量，零 breaking change。已有 Part A/B/C/餐饮公式库用户继续按原方式触发。
- 新依赖 `@guandata/guancli@^1.0.24` 向下兼容 `1.0.21+` 的所有命令面（`metric query` / `card preview -f excel` 等）。

## [2.1.5] — 2026-05-18

### Added

- **`references/restaurant-bi-formulas/`：餐饮连锁 BI 公式实战库** ——
  全新一组 10 个 markdown 文件（**2881 行**），蒸馏自两段连续的餐饮 BI 分析师履职 + 39 个生产 ETL，**已完全脱敏**（品牌名 / 字段指纹 / 产品名 / POS 厂商名 / 路径全部抽象化）。Skill 触发关键词扩充：用户问"如何算复购率/客单价/同店增长"/"怎么判新老客"/"用餐时段怎么分桶"/"为什么会员数对不上"/**"我要写 DWD 宽表/评价 pipeline/财务对账"** 都会路由进来。
  - **`README.md`** — 路由表 + 字段词典 + 5 条最易踩坑 TL;DR
  - **`01-date-and-time.md`**（204 行）—— 实时日期范围、T-1 系列、近 N 天/月/周、用餐时段分桶、时间宏 `{{{...}}}` 三花括号规则、月份截取、日期距离、跨月对齐
  - **`02-customer-and-membership.md`**（700 行）—— 顾客标识跨渠道统一化（4 级优先级回填）、新老客（日/周/月维度）、消费频次 3 口径辨析、人均消费、**RFM 8 类 × 参考营销策略对应表**、**R 阈值多档分级**（单档/三档/四档场景决策表）、跨天 vs 非跨天复购口径、90 天复购分桶、注册前后订单 4 层 CTE 嵌套窗口、累计会员/留存/流失
  - **`03-revenue-kpi.md`**（237 行）—— AC、ADS、ADS_HD、ADT、AUD、Comp、TC_CRM%、NS_CRM%、营收/订单/渠道占比（含 `IF` 分母兜底）、客单分桶、累计消费窗口
  - **`04-channel-and-store.md`**（414 行）—— 业务渠道（堂食/外卖）、订单子渠道大 case（2024 跨年映射）、时效类型、StoreDate 门店日键、成长类型（新店/Comp/次新/非Comp）、注册门店优先级回填、营业天数累计窗口、**多渠道评价 Pipeline 4 个 pattern**（跨年 APPEND / 美团 split vs 饿了么 from_json 图片字段差异 / 堂食打卡+订单双源 JOIN / 总聚合分类）
  - **`05-coupon-and-discount.md`**（160 行）—— 核销率、折扣率聚合级 vs 单笔级、折扣分桶 7 档、券类型分流大 case、注册第一张券、30 日优惠订单比例
  - **`06-sql-utils.md`**（349 行）—— 字符串拆解（LEFT/SUBSTR/INSTR/regexp_extract）、数组聚合（explode-split、collect_set-concat_ws）、开窗排名三件套对比、累计窗口、ClickHouse 多表 LEFT JOIN 模板、COALESCE/IFNULL 三态判断、评价归一化技巧
  - **`07-data-quality-traps.md`**（245 行）—— NULL vs 0 vs 空字符串、三态判断（NULL / `''` / `'null'`）、字段口径歧义、TC 三口径、重复字段名教训、**通用字段词典**（餐饮连锁 A vs B vs 通用对照表）、`input1` 约定、日期边界 `>=` + `<` vs `BETWEEN`、CURDATE/current_date/now 区别
  - **`08-etl-engineering-patterns.md`**（288 行）—— **6 大 ETL 工程范式**：① **10-CTE DWD 宽表底座**（1 个 SQL_SCRIPT 串联 6 张维表 + 8 个 CTE 衍生层）② **轻节点重 SQL vs 重节点轻 SQL 工程哲学**（39 ETL 复杂度分布 + 选择经验法则）③ **财务双源对账**（FULL OUTER JOIN + 浮点精度兜底模板）④ **POS 系统识别 + 渠道归一化**（"不可篡改特征 > 数字编码 > 业务语义 > 原值兜底" 优先级原则）⑤ **会员生命周期多输出**（27 节点 ETL，含归属门店优先级回填）⑥ **Cohort 日期×门店网格**（笛卡尔积 + LEFT JOIN 填零模板）
  - **`09-etl-catalog.md`**（217 行）—— **39 个 V1 生产 ETL 索引清单**：按 11 业务域分类（基础维表层 / DWD 订单事实 / 会员档案 / 顾客行为分层 / 财务营收 / 营销目标 / 私域社群 / 活动券 / 评价管理 / 业务标签 / 数据质量），每个 ETL 给出节点数/输入/输出/SQL_SCRIPT 数/价值点；附复用决策表 + "体量 vs SQL_SCRIPT 占比" 统计分布 + V1 → V2 升级建议 + jq 引用方式

- **`SKILL.md` Part 选择路由表新增条目**：
  - 写餐饮业务公式 / 查字段口径 / 排数据质量坑 / ETL 工程范式 → 直接路由进 `references/restaurant-bi-formulas/README.md`
  - 📚 References 目录新增独立分类 **"餐饮 BI 公式实战库（V2.1.5 新建）"**，列出 10 个 reference 文件
  - 路径表 + 三件套版本对齐：本 skill 版本 `2.1.4` → `2.1.5`

### Changed

- `manifest.json` `version: "2.1.4"` → `"2.1.5"`；`description` 追加 V2.1.5 重大增量摘要
- `package.json` 同上版本号同步 + description 重写突出新增的餐饮公式库与 ETL 范式
- `SKILL.md` frontmatter `version: "2.1.4"` → `"2.1.5"`、主标题、版本头日期 `2026-05-15` → `2026-05-18`

### Notes

- **零 breaking change**：纯 docs 增量 + 索引扩充。老用户 `git pull` / `npm i @supermajia/majia-guanyuan@latest` / ClawHub / `gh skill` 一键升级，现有工作流不受影响。
- **所有内容均已脱敏**：品牌名（A 咖啡/B 麻辣烫 → 餐饮连锁 A/B）、产品/品类指纹（藤椒/麻辣烫/姬松茸/冬阴 等 15 类口味 → 商品风味分类示例）、POS 厂商真实名（甩手/哗啦啦/轩亚云/亮店掌/冥晨 → POS_A~POS_E）、路径（iCloud 绝对路径 → 占位说明）、个人后缀（"—马甲"）全部清理。3 轮 grep 扫描通过零命中验证。

## [2.1.4] — 2026-05-15

### Added

- **`references/guancli-commands.md` § 指标平台 — V2.1.4 起：`metric query` 泛化查询（guancli 1.0.20 新增）** ——
  把 1.0.20 给 `guancli metric query` 加的整套"高级指标分析" flag 完整接入：
  - `--compare yoy|mom|qoq|wow|dod` + `--compare-value value|rate|rawdata` —— 同比/环比/周环/日环，配 value 出绝对值、rate 出变化率、rawdata 出同期原值
  - `--xtd ytd|qtd|mtd|wtd|dtd` —— 年/季/月/周/日累计
  - `--recent 7d|4w|3m|2q|2y`（配 `--recent-base YYYY-MM-DD`）—— 最近 N 周期，业务侧"最近 7 天/4 周"不必再手算日期传 `--filter`
  - `--percentage --percentage-dim 城市` —— 占比，必须配维度
  - `--rank-top N --rank-dim 城市 --rank-order asc|desc` —— Top N 排名
  - `--last` —— 期末值（cumulative 期末快照）
  - `--adv-calc-json` —— 终极兜底，直接传 `AdvMetricSetting` JSON
  含"何时用哪个 flag"判断表 + `400 AdvMetricSetting invalid` 排错提示（多半是指标没配时间维度）。
- **`references/guancli-commands.md` § 页面 & 卡片探索 — `card preview -f excel`（guancli 1.0.20 新增）** ——
  Excel 2003 XML 格式导出，重定向 `> out.xls` 直接 Excel 打开。同时记录：
  - `--limit` 默认值从 50 抬到 10000（业务侧默认场景不再需要手指定）
  - `--sort-asc/--sort-desc` 排序取数下限固定 10000 行，服务端继续截断时命令会拒绝排序避免输出顺序不可信
- **`references/guancli-commands.md` § 全局 flag — `-f excel` 入 format 清单 + V2.1.4 错误捕获说明（guancli 1.0.21）** ——
  1.0.21 修了 CLI 运行时报错附带 `Usage:` / `Available Commands:` 大段帮助的 bug。本 skill Part B 的报错速查脚本（`guancli ... 2>&1 | head -n 5` 模式）现在能拿到干净错误信息，不会被 usage 长串覆盖。
- **`SKILL.md` § "guancli V1.0.21 新能力（V2.0 / V2.1.4 同步）"新增子节"V2.1.4 新对齐：1.0.20 / 1.0.21 增量"** ——
  把上述三项增量做成路由级提示，告诉 agent "用户问同比/累计/最近/占比/排名/Excel 导出/Part B 报错捕获" 时该想到这些 flag；详细命令面下沉到 references。

### Changed

- **`SKILL.md` 章节标题 + 元数据**：
  - 章节标题 `## guancli V1.0.19 新能力（V2.0 同步）` → `## guancli V1.0.21 新能力（V2.0 / V2.1.4 同步）`
  - 章节首段 `@guandata/guancli@1.0.19 的命令面` → `@guandata/guancli@1.0.21 的命令面`
  - 三件套角色表：官方 `guancli` 版本 `1.0.19` → `1.0.21`、majia-guanyuan `2.1.3` → `2.1.4`，并在官方 guancli 主要角色栏补"指标泛化查询 + card preview Excel 导出"
  - Part B 引言 `基于 @guandata/guancli@1.0.19 的实证记录` → `基于 @guandata/guancli@1.0.21 的实证记录`
  - 版本头 `V2.1.3（2026-05-14）`/`@guandata/guancli@^1.0.19` → `V2.1.4（2026-05-15）`/`@guandata/guancli@^1.0.21`
  - openclaw install 段 npm package 约束 `^1.0.19` → `^1.0.21`
  - frontmatter `version: "2.1.3"` → `"2.1.4"`
- **`manifest.json`**：`version` 2.1.3 → 2.1.4；`dependencies.node[0]` `@guandata/guancli@^1.0.19` → `@guandata/guancli@^1.0.21`；description 末尾追加 V2.1.4 摘要句。
- **`package.json`**：`version` 2.1.3 → 2.1.4；description 末尾追加 V2.1.4 摘要句（含 metric 泛化 flag 全清单 + card preview excel/limit/sort + 1.0.21 错误输出 fix）。
- **`README.md` / `README.en.md`**：版本记录顶部插入 V2.1.4 entry（中英文），保留 V2.1.3 entry。
- **`ATTRIBUTIONS.md`**：`@guandata/guancli` Version `1.0.19` → `1.0.21`。

### Notes

- **零 references / templates 新文件** —— V2.1.4 是 docs-only refresh + dep bump，完全在 `references/guancli-commands.md` 和 `SKILL.md` 内增量，没有新建 reference 章节或 template 文件。
- **依赖约束语义** —— 老约束 `^1.0.19` 按 semver 已经能装到 1.0.21；这次显式 bump 到 `^1.0.21` 是为了在 manifest / SKILL.md / openclaw install 段把"对齐基线"写明，避免下游 agent 用更老的 1.0.19 跑本 skill 的 metric 泛化查询章节示例时找不到 flag。
- **不引入新工作流** —— `card preview -f excel` 不替代 Part B 的 ds preview / dataset CRUD 任何环节；metric 泛化查询不替代 ChatBI 主题问数。这次只是把已有的 metric/card 探索章节升级到命令面更宽的版本。
- **业务价值校准** —— 1.0.20 的 metric 泛化查询是这次 release 最重要的变化：以前 BI 后台要点开"高级计算"面板才能算的同比/年累计/Top N 现在一行命令出数，Part B 治理扫描完做"指标 → 业务报表"翻译时少一次后台往返。

### Why this is its own version

V2.1.3 已经把 npm + ClawHub + GitHub release 锁定，两个 registry 都拒绝同版本号重发（`ConvexError: Version already exists` / `You cannot publish over the previously published version`）。本次是命令面同步 + 文档增量 + dep bump，按 V2.1.x 既有节奏走 PATCH bump 即可——和 V2.1.3 同款 docs-only 模式，但带 dep 约束 bump，所以不能复用 V2.1.3 tag。

## [2.1.3] — 2026-05-14

### Added

- **`docs/architecture.svg`** —— v2.1.x 功能说明图全面刷新。原图是 V1.5.0 时代
  的"三块拼图"信息架构，没反映：① V2.0.0 的 `majia-guanyuan` 重命名；
  ② V2.1.0 的 `@guandata/guanvis-skill` 内网 Nexus 三件套共存；
  ③ V2.1.1 的 Part C-12 HTML 应用化看板生成。新版图重新设计为：
  - **顶部 header**：版本 chip（v2.1.3 · 2026-05-14，深底黄字 pill）+ 工具无关副标
  - **三件套共存条带**：guancli 1.0.19（公网必装基底，蓝）/ guanvis-skill 0.1.13
    （内网 Nexus 可选增强，紫）/ majia-guanyuan 2.1.3（当前 skill，绿，带"当前"标）
  - **Part A 卡片**：保留 26 图表 / 26 聚合 / 13 操作符等清单，新增"V2.1 路由"
    底部提示框（标准卡片 → guanvis-skill DSL，本 skill `create-and-get` 作 fallback）
  - **Part B 卡片**：保留 11 API / 8 维去留判断 / 五层架构等，新增"B-17 ExecPlan"
    底部高亮（先验数据 → ExecPlan → 重写 → 双跑对比 → 切流，琥珀色块）
  - **Part C 卡片**：上半部分压缩 C-1 ~ C-11 既有路线（renderChart 契约 / 5 种 data
    形态 / z-index 基线 / 生命周期销毁），下半部分新增 **C-12 NEW 高亮模块**
    （粉紫渐变边框 + glow 阴影 + NEW chip）：触发词清单 / 6 模块默认故事线 /
    GDHTML 12 个 API / selector descriptor patch / 12 步工作流 / 4 层验收
  - **底部基础设施条**：10 类报错 / 30 条法则 / 60+ 战例（数字校准为 77 ETL /
    251 数据集 / 86 看板）/ 渐进式披露（标 v1.5 引入，-1.2 万 token / 次）
  - **footer install**：补 npm 安装路径 `npm i @supermajia/majia-guanyuan`，
    与 gh skill / npx skills / `/plugin marketplace` 并列

- **`docs/architecture.png`** —— 2880×1840 @2x DPI 渲染产物，Chrome headless
  生成，覆盖中文字体（-apple-system / PingFang SC / Microsoft YaHei fallback）。
  npm 包页面 / ClawHub package 页面如果不支持 SVG 渲染，可用 PNG 作为
  fallback；社交媒体发布也直接拿 PNG。

### Changed

- **`package.json#files`** —— 把 `docs/` 加进 npm tarball。V2.1.2 修了
  `templates/` 的同一类问题，但 V2.1.1 引入 `docs/architecture.svg` 时也忘了
  列 `docs/`，所以 V2.1.2 之前 npm install 用户在 README 渲染时其实是看不到
  capability map 的（broken image）。
- **`package.json#description`** —— 末尾追加 V2.1.3 摘要句。
- **SKILL.md / README.md / README.en.md** —— 版本号、徽章、alt 文本、
  作者签名版本行、"版本记录"段全部对齐到 V2.1.3 / 2026-05-14。
- **`manifest.json#version`** + **`.skill-sync.json#version`** 同步。

### Notes

- **零 references / templates 变更** —— V2.1.3 是 docs-only patch，
  `references/part-c-html-dashboard.md` / `templates/html-dashboard/` /
  `references/guancli-commands.md` 等所有 V2.1.x 引入的核心内容保持原样。
- **不动现存命令面 / API / 路由规则** —— Part A/B/C 的实操章节、SKILL.md
  Part 选择表、与官方 skill 共存表全部保持 V2.1.2 状态。
- **依旧没有 npm dependencies 变化** —— `docs/architecture.png` 是 build
  产物（headless Chrome 一次性渲染），不需要任何运行时依赖。

### Why this is its own version

V2.1.2 时整个 release pipeline (npm + ClawHub + GitHub release) 已经锁定，
两个 registry 都拒绝同版本号重发 (`ConvexError: Version already exists`),
所以 docs-only 改动必须走 patch bump。两者一致行为：
- npm publish 2.1.2 → "You cannot publish over the previously published version"
- clawhub skill publish --version 2.1.2 → `ConvexError: Version already exists`

## [2.1.2] — 2026-05-14

### Fixed

- **`package.json#files`** —— 补上遗漏的 `templates/` 条目。V2.1.1 引入的
  `templates/html-dashboard/` 模板包（GDHTML runtime + 2 起手模块 +
  `patch_selector_linkage.js`）在 V2.1.1 时因 `files` 字段没列 `templates/`，
  导致 `npm publish` 打出来的 tarball 不包含整个目录 —— **通过 `npm install
  @supermajia/majia-guanyuan` 安装的用户拿不到任何模板文件**。这次补上后，
  npm 安装路径也能拿到完整的 V2.1.1 内容。

### Notes

- **零内容变更** —— V2.1.2 相比 V2.1.1 只差一行 `"templates/"`（加进 files
  数组）+ 版本号同步。`references/part-c-html-dashboard.md` /
  `templates/html-dashboard/` / `references/guancli-commands.md` 等所有
  V2.1.1 引入的内容保持原样。
- **其他安装路径不受影响** —— GitHub clone / `gh skill install` /
  ClawHub install / `npx github:maojiebc/majia-guanyuan install` 在 V2.1.1
  时就已经拿到完整 `templates/`（它们走 git 而不是 npm tarball）。**只有 npm
  install 用户需要装 2.1.2 才能拿到模板包**。
- **npm 用户建议直接跳过 2.1.1**：V2.1.1 的 npm 包是不完整的，从
  V2.1.0 升到 V2.1.2 等同于完整拿到 V2.1.1 的所有内容 + npm files 修正。

### How this was caught

`npm pack --dry-run` 在 V2.1.1 上线后对比 35 个 tarball 文件清单时发现 ——
references/ 都在但 templates/ 整个目录缺失。GitHub Release / ClawHub
package id `k97adk7c2m92w508gpskxv3dw986p8xk` / 4 个本地 agent 副本均
正常含 templates/。Hotfix 路线选择 patch-of-patch (v2.1.2) 而非 force-push
v2.1.1 tag，以避免已 clone 用户的 ref 漂移。

## [2.1.1] — 2026-05-14

### Added — Part C-12：HTML 应用化看板生成

- **`references/part-c-html-dashboard.md`**（~360 行）— 完整方法论 15 节，把
  2026-05-14 在 `app.guandata.com` 上 `<demo-domain>` 实例的 `马甲—测试`
  页面实测沉淀的 18 个核心要点固化为可执行手册（所有资源 ID 与销售数值已脱敏
  为占位符与粗粒度）：
  - 何时切到 HTML 应用看板（用户说"更高级/应用化/不限标准看板"的触发词清单）
  - 6 模块默认故事线（总览 → 趋势 → 结构 → 四象限 → 行动队列）
  - **SDK vs ECHARTS_LITE 决策**（混排型 / 经营叙事一律走 `CustomChartSubType.SDK`）
  - **dataView contract** —— HTML 模块的真实数据接口，列式 `data[N][i] = {name, data}`
  - 共享 runtime `GDHTML` 的 12 个 API（safeCols / rows / col / money / yuan /
    pct / esc / bar / stacked / lineSvg / scatterSvg / mount）
  - **24 字符 alphanumeric ID 严格校验** + dataView 不跨 custom chart 复用
  - **selector → custom chart dataView 联动 descriptor patch**（弥补 `guanvis-skill`
    DSL `.linkToAll()` 的盲区，绕开 `/api/card/.../edit/session` 的"只能在草稿页面
    执行" 60004 报错）
  - 12 步 pack → patch → upload → verify 工作流（含 zsh `noglob` / `find -delete`
    glob 兼容、`._package.zip` 不固定名解决方案）
  - **字段粒度后缀兼容**（`月份` / `月份 (月)` / `年月` / `year_month` 互认）
  - 四层 API 验收清单（打包 / Page 卡数 / custom chart 内容 / dataView 出数 +
    selector 联动），明确"浏览器截图不可靠（iframe / GPU 渲染黑屏），API 回读
    为主验收"
  - 12 类常见错误表（Card ID 25 字符、resource ID already used、selector 不影响
    HTML 模块、`/api/card/.../edit/session` 60004、`fromjson` object cannot be parsed、
    趋势图月份列空、`card data --pg-id` 不存在、中文 jq 字段报错、zsh `no matches
    found`、`._package.zip`、Chrome 截图黑屏、`data[0]` undefined）

- **`templates/html-dashboard/`** —— 起手模板包：
  - `charts/html_common.js` — GDHTML 共享 runtime（safeCols / money / yuan / pct /
    esc / bar / stacked / lineSvg / scatterSvg / mount + 粒度后缀别名表）
  - `charts/html_base.css` — 共享样式（gd-card / gd-kpi / gd-list / gd-table /
    gd-tag / gd-grid-2/3/4 响应式）
  - `charts/html_executive.html` + `.js` — 经营驾驶舱（KPI 行 + 城市 Top + 低效/
    样板门店双列）
  - `charts/html_trend.html` + `.js` — 月度渠道趋势（折线 + 12 个月堆叠条 + 图例）
  - `scripts/patch_selector_linkage.js` — CLI 参数化 patch 脚本（`--selector
    <name>:<fdId>` + `--targets <cdId,...>`），自动写 `descriptor.json.bak`
    备份，兼容 `card.settings` 的 string / object 两种形态
  - `README.md` — 模板使用说明 + 起步命令

### Changed

- SKILL.md frontmatter `description` 扩词，加入 `HTML 看板/应用化/更高级/
  不限标准看板` 等 V2.1.1 触发词，让 agent 在用户说"更高级"时主动路由到本
  skill 而不是按标准 BI 看板交付。
- SKILL.md Part 选择表新增 Part C-12 路由行。
- SKILL.md Part C 末尾新增 **C-12 章节**（路由说明 + 两条不能跳的坑 +
  references/templates 链接）。
- SKILL.md References 目录新增 `part-c-html-dashboard.md` 索引行。
- **`references/guancli-commands.md`** —— 修正 `card preview` 命令面（V2.1 起
  没有 `--pg-id` flag，老写法 `card data <id> --pg-id <pg_id>` 已废弃），
  新增 `.data // .response // .` jq 兼容速查、`settings` string/object 双形态
  jq 兼容、中文字段 bracket 语法（`jq -r '.[0]["销售额"]'`）。
- SKILL.md 标题行、frontmatter `metadata.version`、`manifest.json#version`、
  `package.json#version` 与 description、README / README.en 徽章版本号、
  "版本记录" 段全部对齐到 V2.1.1 / 2026-05-14。

### Notes

- **没改 v2.1.0 新建的 `internal-nexus-install.md`** —— guanvis-skill 内网安装
  路径保持不变。
- **没改 Part C-1 ~ C-11**（既有的"既有页面注入 hack"路线）—— 与 Part C-12
  的"从零生成 HTML 应用看板"路线并行存在，共享 runtime 契约
  `renderChart(data, ...)`、dataView 取数模型、API 验证规则，但工具链不同
  （C-11 是 runtime DOM hack，C-12 是发布期 DSL + descriptor patch）。
- **没改 dependencies / engines** —— V2.1.1 是 patch 版本，纯文档与模板增量；
  `templates/html-dashboard/` 不需要新 npm 依赖（patch_selector_linkage.js
  纯 Node fs/path，无外部依赖）。

### Verified

- 6 个 HTML 模块全量上线（`guanvis-skill upload` 报 `42 succeeded`）✅
- 目标页卡数 `41`、`城市` / `门店类型` selector 目标从 11 扩到 22 ✅
- HTML dataView 全量 ~7.37 亿 / `城市 EQ 上海` 过滤后 ~6800 万 /
  `门店类型 EQ 交通枢纽店` 过滤后 ~9700 万 ✅（粗粒度，原始精确值已脱敏）

## [2.1.0] — 2026-05-13

### Added

- **`references/internal-nexus-install.md`** — 通用"内网 Nexus tarball 安装手册"，
  覆盖观远官方 `guan*-skill` 系列从微信传 tarball 到 `<bin> install-skill` 的
  四步法。**重点收录 `xattr -dr com.apple.quarantine` 这一步**——2026-05-13
  装 `guanvis-skill@0.1.13` 时第一次 `--help` 直接 SIGKILL 的根因，没有任何
  stderr 输出，纯靠 `xattr -l` 才查出 `com.apple.quarantine: 0082;...;WeChat;`
  标记。新人/未来的自己肯定再撞，必须沉淀。
- SKILL.md 顶部新增 **"V2.1 升级提示"** 段——明确 `guanvis-skill@0.1.13` 已通过
  观远内网 Nexus 私服 (`https://app.mayidata.com/nexus/repository/guandata-web/`)
  上线，公网 npm 仍 404；其他 4 个兄弟 skill (`guanetl-skill / guands-skill /
  guanexport-skill / guanadmin-skill`) 公网 + 内网均未确认发包。
- SKILL.md "写卡片前必读" 段顶部新增 **V2.1 路由提示**：标准 30+ 图表/Page
  装配需求优先路由到 `guanvis-skill` 的 JS DSL（`card_*.js` / `page.js`），
  本 skill 的 `create-and-get` / `create-card` 保留作为 fallback + payload
  底层参考。超出官方组件能力的视觉定制（双 Y 轴叠加、ECharts 自定义渲染、
  图例改圆点、tooltip HTML 重写、固定卡片/overlay）继续走 Part C。

### Changed

- "与官方 `guancli` skill 的共存" 段从**两件套对照表**升级为**三件套分工表**
  （`guancli` 1.0.19 / `guanvis-skill` 0.1.13 / `majia-guanyuan` 2.1.0），
  每行明确版本、主要角色、何时触发。原表述"5 个兄弟 skill 2026-05-12 全部
  404"修正为"vis 已经能通过内网 Nexus 装，其他 4 个仍 404"。
- Part B 顶部的"全部 404"⚠️警告同步更新，指向 `internal-nexus-install.md`
  作为 `guanvis-skill` 的安装路径，Part B 的 ETL 写入/direct-save/execute
  路径保持不变（等 `guanetl-skill` 落地后再考虑路由切换）。
- SKILL.md frontmatter `metadata.version` `2.0.1` → `2.1.0`；
  `manifest.json` `version` 同步；`package.json` `version` + description
  补充 V2.1 摘要；标题行、作者签名行、"版本记录"段、References 目录索引
  全部对齐到 V2.1.0 / 2026-05-13。
- SKILL.md 作者签名行新增**可选依赖**标记：`@guandata/guanvis-skill@^0.1.13`
  （内网 Nexus 私服分发），与必装的 `@guandata/guancli@^1.0.19` 区分。

### Notes

- **没改 references/ 已有 12 个文件的核心内容**——只新增 `internal-nexus-install.md`。
  Part A 命令面、Part B-17 SmartETL 改写方法论、Part C 自定义图表 playbook、
  ExecPlan 规范、张进 CTO 原文等保持原样。
- **没改 `npm engines` / dependencies**——V2.1 不强制依赖 `guanvis-skill`，
  它是可选增强，没装也不影响 Part B/C 全部功能。
- V1.x 历史叙事（"Renamed guandata70 → guanyuan-majia" 等）继续完整保留。

## [2.0.1] — 2026-05-12

### Changed
- `manifest.json` `displayName`: `"Majia-Guanyuan · Guandata BI Skill"` → `"观远 BI · 马甲实战版"`. ClawHub 卡片大标题从该字段读取，旧值在卡片上显示为英文 "Majia Guanyuan"，与品牌"超级马甲"的中文调性不一致，统一为中文营销名。
- `slug` 保持 `majia-guanyuan`（URL / `npx` / `gh skill install` 仍走该名），仅展示名变更。

## [2.0.0] — 2026-05-12

### BREAKING / Renamed
- **Skill renamed `guanyuan-majia` → `majia-guanyuan`** to align with the
  `majia-*` family naming style (`majia-ota-skill`, `majia-video-png`,
  `majia-txt`, etc.). Three coordinated renames:
  - npm package: `@supermajia/guanyuan-bi` → `@supermajia/majia-guanyuan`
  - GitHub repo: `maojiebc/guanyuan-majia` → `maojiebc/majia-guanyuan`
    (GitHub auto-redirects the old URL; existing clones continue to work
    until users update `git remote set-url origin`)
  - npm bin: `guanyuan-bi` → `majia-guanyuan`
  - All file paths in `manifest.json` `compatibility.installPath`, README
    examples, and SKILL.md install snippets updated.
- Historical narrative in CHANGELOG / README still references the legacy
  names for accuracy (e.g. V1.0 "Renamed guandata70 → guanyuan-majia"
  preserved verbatim).

### Added — command surface aligned with `@guandata/guancli@1.0.19`
- **`guancli chatbi`** documented in `references/guancli-commands.md` —
  `list-theme` / `query` (L1 theme query) / `insight` (L2 root-cause).
  ⚠️ Our test BI instance returns `5001 No static resource` because the
  ChatBI Public API module is not deployed there; the commands are
  reachable on instances with the module enabled.
- **`guancli app`** — `create` / `publish` for SuperApp templates.
- **`guancli status`** — top-level connectivity probe, distinct from
  `auth status` (which only inspects the local token).
- **Multi-environment auth** — full `auth list / use / modify / remove /
  whoami / detect-domain` matrix + `--profile` flag + `GUANCLI_PROFILE`
  env var documented. Token persistence path
  `~/Library/Application Support/guancli/config.json` made explicit.

### Added — SKILL.md routing & coexistence
- New section in SKILL.md Part A: "guancli V1.0.19 新能力（V2.0 同步）"
  routes agents to the new chatbi/app/status/auth blocks.
- New section: "与官方 `guancli` skill 的共存" — clarifies that the
  official `guancli` skill (installed via `guancli install-skill`, 2026-05-11)
  is read-only + ChatBI, while `majia-guanyuan` covers write operations
  + methodology + 60+ ETL war stories. Guidance for resolving double-trigger
  ambiguity by removing `~/.claude/skills/guancli`.
- Part C 章节顶部标注社区平行项目 `@wubaoqi/guan-chart-kit` (React+ECharts
  components for Guandata) + `@wubaoqi/guan-chart-kit-usage-skill` — both
  published 2026-04-29 by Guandata maintainer wubaoqi. Notes the routing
  difference (component vs HTML/JS injection).

### Changed
- `Node.js engines` requirement raised from `>=14.0.0` to `>=20.0.0` to
  match `@guandata/guancli`'s installation guide (Node 20+, 22+ recommended).
- Part B intro note rewritten: previously called out only `guanetl-skill`
  as missing from npm; now names all five sibling skills (`guanetl-skill`
  `/ guanvis-skill / guands-skill / guanexport-skill / guanadmin-skill`)
  with the 2026-05-12 npm 404 verification timestamp.
- `package.json#description` and `manifest.json#displayName` updated to
  reference V2.0 rename.

### Deferred to next release
- **Migrate `scripts/guandata.py` auth to guancli token** — the Python
  client still maintains its own `login() → self._token` flow (2789 lines,
  fully independent of guancli's token storage). Removing the
  `password` field from `config.json` requires reworking `_relogin_if_needed`
  to read `profiles.<name>.uIdToken` from
  `~/Library/Application Support/guancli/config.json`. Scoped out of V2.0
  to keep the release pure-documentation / pure-metadata.
- **`config.example.json` password field removal** — paired with the above.

### Verified
- `npm install -g @guandata/guancli` → 1.0.19 on Node 25.6.1 ✅
- `guancli auth status` shows valid uIdToken, password mode, 401 auto-relogin ✅
- `guancli chatbi list-theme` → 5001 (instance limitation, command shape correct) ✅
- All keyword renames: 0 residuals for `guanyuan-majia`,
  `@supermajia/guanyuan-bi`, `maojiebc/guanyuan-majia`.
- Historical narrative restorations: 8 entries verified manually
  (V1.0 rename, V1.4.0 npm path, V1.5.1 npm-to-git transition).

## [1.7.3] — 2026-05-11

### Added
- **Author/contact block appended to `SKILL.md` end** — ClawHub renders
  `SKILL.md` (not `README.md`) on the skill listing page; without this
  the 6-row channel table that v1.7.2 added to `README.md` wasn't
  visible to ClawHub visitors. Block sits after all agent instructions
  so it doesn't pollute the active context during invocation.

Follows `majia-ota-skill` v0.6.1 two-placements rule.

## [1.7.2] — 2026-05-11

### Changed
- **Author/contact section consolidated** — removed the duplicate `## 作者` /
  `## Author` block at the bottom of `README.md` and `README.en.md` (it duplicated
  channels already covered by the canonical `## 👤 作者 / 联系` template above).
- **Skill version badge** synced from stale `v1.6.0` to `v1.7.2`.

### Fixed
- **ClawHub link** in author/contact template — `https://clawhub.ai/maojiebc`
  → `https://clawhub.ai/p/maojiebc` (followed `majia-ota-skill` v0.5.2 template fix).

## [1.7.1] — 2026-05-11

### Security / Sanitization
- **Removed all business-identifying data** from public docs and code examples.
  Previously, docstring examples in `scripts/guandata.py`, multiple references
  pages, `docs/architecture.svg`, and the B-15 ID quick-reference contained
  real customer brand name, real store name, real internal directory IDs, and
  customer-specific field naming (`销售额`, `实收金额`, `客户数` etc.).
  All replaced with generic equivalents (`销售额`, `实收金额`, `客户数`, `示例门店A`,
  `城市A/B`, `<v2_etl_dir_id>` placeholders). No code behavior change.

## [1.7.0] — 2026-05-11

### Added
- **Token disk persistence** — JWT saved to `.cache/token.json`, survives across
  process restarts. Three-tier auth cascade: disk cache → in-memory → API login.
  Eliminates redundant `/public-api/sign-in` calls on every invocation.
- **401/403 auto-retry** — `get_card_data` now catches server-side token rejection,
  force re-authenticates, and retries the request once before failing.
- **CSV metadata sidecar** — `get-card-data` and `create-and-get` now emit a
  `_meta.json` companion alongside each cached CSV, containing field-level metadata
  (name, type, metaType, fieldId, granularity, alias, annotation, role).
- **`status` command** — one-shot diagnostics: config, token validity, cache stats.
- **`set-token` command** — paste a JWT from the browser to bypass credential login.
- `extract_field_metadata()` static method on `GuandataClient`.
- `ensure_auth()` public method replacing explicit `login()` in all 13 cmd functions.

### Changed
- All cmd functions now call `ensure_auth()` instead of unconditional `login()`.
- Command skeleton in SKILL.md updated from 8 to 10 commands.

## [1.6.0] — 2026-05-10

### Added
- `.claude-plugin/marketplace.json` — enables Claude Code plugin marketplace
  install (`/plugin marketplace add maojiebc/majia-guanyuan`). Adds a fourth
  install path alongside `gh skill`, `npx skills`, and clone+copy.
- `CHANGELOG.md` — this file. Consolidates v1.1 → v1.6.0 history that was
  previously scattered across commit messages and only two GitHub Releases.
- `docs/architecture.svg` — a one-page Part A / B / C capability map embedded
  near the top of the README, so the project's three-pillar story is visible
  before a reader scrolls 22 KB of text.
- README "作者 / 联系" section with email, GitHub, ClawHub, X, 小红书,
  公众号 channels.
- `manifest.json` `contact` block (email + GitHub + ClawHub) so non-README
  consumers (registries, agents, indexers) can reach the author.
- LICENSE copyright line: 中文署名 "超级马甲" alongside `maojiebc`.

### Changed
- README signal density: visual diagram pulled the 60+ ETL stories /
  10 报错手册 / 30 条法则白皮书 numbers out of the body into a glance.

## [1.5.3] — 2026-05-09

### Added
- ClawHub scanner-warning documentation (one of the publish-time warnings is
  expected and explained in SECURITY.md / README).

### Changed
- Distribution metadata polish (manifest, badges, attributions).

## [1.5.2] — 2026-05-09

### Added
- ClawHub initial publication. Skill is now installable via ClawHub /
  OpenClaw registry in addition to GitHub.

## [1.5.1] — 2026-05-09

### Changed
- npm path simplified — git is the single source of truth. Skill is no longer
  published as an npm package; `bin/install.js` and `npx github:` flows still
  work for one-line install.

## [1.5.0] — 2026-05-09

### Changed
- **Progressive disclosure refactor.** `SKILL.md` reduced from 2087 → 913
  lines (-56%) by moving deep references into the `references/` directory,
  loaded on demand. The frontmatter description and the top-level pillars
  stay in context; the war-story detail is fetched only when the user's
  task hits that case.

### Fixed
- README / AGENTS.md / ATTRIBUTIONS.md re-synced to v1.5.0 reality after the
  refactor.

## [1.4.0] — 2026-05-09

### Added
- npm package path: `npx @supermajia/guanyuan-bi install` one-liner for users
  who prefer node-based install over `gh skill` or clone.

## [1.3.1] — 2026-05-09

### Fixed
- External-review patch:
  - Code-fence consistency across SKILL.md
  - DELETE-gate language (delete data-source before etl)
  - Task-traversal fix in audit walker

## [1.3.0] — 2026-05-09

### Added
- **Tool-agnostic compatibility.** Verified install paths for
  Claude Code / OpenClaw / Codex / Hermes(gbrain). `AGENTS.md` added at repo
  root for Codex + Hermes projects that read AGENTS.md as resolver.

## [1.2.0] — 2026-05-09

### Added
- **OpenAI Codex `ExecPlan` spec adopted** for SmartETL rewrite engineering.
  All v2→v3 batch refactor flows now produce ExecPlan-style 4-deliverable
  outputs (plan / sql / verify / dispatch).

## [1.1.0] — 2026-05-09

### Added
- Initial public release. Bundled three pillars:
  - **Part A** — Data query + card creation (26 chart types, 26 aggregations,
    13 filter operators, 6 date granularities)
  - **Part B** — ETL governance + write (11 实测 endpoints, 5-layer
    ODS/DIM/DWD/DWS/APP architecture, dual-source field-usage audit,
    direct-save schema, task-error真错误定位, delete topology)
  - **Part C** — Custom chart development & debugging (renderChart 4-arg
    runtime contract, 5 data shapes, payload_json truncation handling,
    z-index baselines, MutationObserver loop traps)
  - 10 类 ETL 高频报错修复手册
  - CTO 张进的全链路重写方法论（4 件交付 + 8 条硬规则 + 5 步标准工作流）

[2.0.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v2.0.0
[1.7.1]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.7.1
[1.7.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.7.0
[1.6.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.6.0
[1.5.3]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.5.3
[1.5.2]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.5.2
[1.5.1]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.5.1
[1.5.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.5.0
[1.4.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.4.0
[1.3.1]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.3.1
[1.3.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.3.0
[1.2.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.2.0
[1.1.0]: https://github.com/maojiebc/majia-guanyuan/releases/tag/v1.1.0
