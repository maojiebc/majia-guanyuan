# 观远 BI · 马甲实战Free（majia-guanyuan）

<p><img src="assets/icon-squircle.svg" alt="观远 BI · 马甲实战Free" width="80"></p>

> **拒绝早会报数社死与 AI 删卡炸毁下游看板！** —— 由 **超级马甲（`@maojiebc`，14 年一线商业分析 + 60+ 张生产写入实证）** 沉淀的「观远生产防弹衣」。`观远 BI · 马甲实战Free`（`Guandata BI · Majia Free`）零门槛帮你一秒选对观远官方七个工具（`guancli` / `guanvis` / `guanetl` / `guanwf` / `guands` / `guanmetric` / `guandataservice`），内置**五条防数据事故铁律**与 **2 分钟单张卡片口径 5 步快速体检急救包**。

[![Skill Version](https://img.shields.io/badge/skill-v4.0.3-blue)](./SKILL.md)
[![GitHub Release](https://img.shields.io/github/v/release/maojiebc/majia-guanyuan?label=release&color=success)](https://github.com/maojiebc/majia-guanyuan/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Guandata BI](https://img.shields.io/badge/Guandata-BI_6.x_/_7.x_/_8.x-purple)](https://www.guandata.com/)

**[English README](README.en.md)** · 中文说明 ↓

---

## 🔥 你是不是也在观远 BI 里撞上过这 3 个流血翻车现场？

1. **老板急着要全量经营数，`execute-sql` 突然弹 `5001` 权限锁死** —— 直查接口用不了，只能对着被截断的千行预览表干瞪眼，不敢拿残缺样本凑总数？
2. **改一张底层数据集或卡片，普通 AI 直接给你“删旧建新”** —— 原来的资源 ID 一丢，瞬间把高管定时订阅、行列权限和下游 15 张看板的引用关系全部炸飞？
3. **看板上的数跟业务体感对不上，早会当场社死** —— 找了半天才发现取数漏带了页面隐藏默认筛选，或者普通大模型偷偷心算百分比算错小数点？

### 碾压市面凑数模板的 3 大实战稀缺壁垒

- **壁垒一：不是通用 SQL 说明书，而是 14 年一线商业分析 + 60+ 张生产写入实证踩出来的「观远防弹衣」** —— 专治官方手册不写、通用大模型十次有九次乱编参数的真坑。
- **壁垒二：全网独有的「无脚本确定性核验 + 企业级签字单交付」** —— `观远 BI · 马甲实战Pro` 配齐分块取数覆盖率核验、修改前《下游血缘影响评估单》、交付前《看板口径逐格对账验收签字单》，交出去的每一组数都经得起老板和财务挑刺。
- **壁垒三：越用越懂你的「跨月租户工作区记忆（`.majia-guanyuan/`）」** —— `观远 BI · 马甲实战Pro` 自动记住你家实例是 v6 还是 v7、哪些表报 `5001`、核心宽表 ID 与默认剔除口径，下个月查数不用从头交代一遍！

---

## 💰 算清这笔账：`马甲实战Free` 立即上手 vs `9 元/月` 雇走贴身 BI 架构师

一次早会报数翻车或误删核心看板推倒重搭，至少赔进去**两个通宵和你在老板面前的专业信任**；请外部顾问排查一次整库混乱动辄**数千元**。
- **日常单卡快检与标准命令路由**：直接用本仓库的 **《观远 BI · 马甲实战Free》**，100% 免费、开箱即用！
- **深水区攻坚与跨月省心运维**：打开 **腾讯 WorkBuddy → 技能市场 → 搜索 `马甲实战` 或 `观远 BI · 马甲实战Pro`**，**仅需 `9 元/月`（不到一杯咖啡钱，每天 3 毛钱）**，直接把 30+ 项深水区专册与企业签字模板抱回工位：

| 真实工作痛点与交付物 | 观远 BI · 马甲实战Free（本仓库 · 免费急救包） | 观远 BI · 马甲实战Pro（WorkBuddy 专享 · `9 元/月`） |
|---|---|---|
| **官方七个工具怎么选、怎么防低级写入事故** | ✅ 七组件快速路由表 + 常用安全命令速查 + 五条防事故铁律 | ✅ 完整支持（额外含每周官方新版兼容基线与双装冲突排障） |
| **发高管群前核对指标口径（防早会社死）** | ✅ 单张卡片 5 步快速体检清单（2 分钟拦住常见错漏） | ✅ 整页多卡逐格原始值硬核对 + **《看板口径逐格对账验收签字单》** |
| **下个月复盘还要重新交代版本、底表和排除门店？** | 每次新会话需手动交代 | ✅ **`.majia-guanyuan/` 跨月租户工作区记忆**（自动记住 v6/v7、5001、核心表与默认筛选） |
| **`execute-sql` 弹 `5001` 锁死，怎么拉全量数？** | 基础状态确认方向 | ✅ **受限安全汇总 + 大表串行分块预检 + 无脚本确定性不漏不重核验 + 数字出处卡** |
| **改核心宽表或管 30+ 张表，怕炸断下游 15 张看板？** | 基础只读安全提醒 | ✅ **页面+下游双源字段审计 + 10 类引擎报错修复 + 可视化流程改写 SQL +《下游血缘影响评估单》** |
| **应用级 HTML 经营看板 / 门店手机成绩单 / v7 `60004` / 开放应用** | 基础排查方向 | ✅ **高密度 HTML 看板模板 + 连锁门店手机成绩单 + v7 草稿发布与手机布局注入 + 开放应用排障** |

> 🚀 **马上解锁 Pro**：打开 **腾讯 WorkBuddy → 技能市场 → 直接搜索 `马甲实战` 或 `观远 BI · 马甲实战Pro`**（按月订阅 `9 元/月`）。

---

## ✨ `马甲实战Free` 开箱能帮你做什么

1. **一秒选对官方工具**：观远官方一共有 7 个工具，新手常搞不清查指标找谁、改表单结构找谁、截图导出找谁。`马甲实战Free` 直接按你要干的活匹配最准的官方命令，不绕弯路。
2. **五条铁律拦住低级数据事故**：禁心算数值、先锁时间与页面默认筛选、原地更新保住原 ID 绝不删旧建新、写后必回读核对数字、报数前先用大白话讲清口径。
3. **单张卡片 5 步快速体检**：内置现成快检清单（[metric-quick-check-template.md](references/metric-quick-check-template.md)），报数前按「时间两端 → 默认筛选 → 原始值单位 → 行数截断 → 可加性」五步过一遍，安心发群。

---

## 📦 快速安装与前置准备

### 第一步：安装观远官方工具包并登录一次

本技能不收集也不保存你的任何密码，所有连接都直接走观远官方工具：

```bash
# 1. 安装观远官方工具包（包含 guancli / guanvis / guanetl / guanwf / guands / guanmetric / guandataservice）
npm i -g @guandata/guanskill
guanskill install-skill

# 2. 登录你的观远账号（登录一次即可，七个官方工具共用）
guancli auth login
```

### 第二步：安装本免费版技能

```bash
# 方式 A：通过 ClawHub 一键安装
clawhub install guanyuan-majia

# 方式 B：通过 GitHub CLI 安装
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent claude-code --scope user
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent codex --scope user

# 方式 C：直接克隆到对应工具的 skills 目录
git clone https://github.com/maojiebc/majia-guanyuan.git ~/.claude/skills/majia-guanyuan
```

---

## 🚀 怎么提问最好用（直接复制就能试）

- **查数与选命令**：「我想查观远里『经营日报』这张看板下面每张卡片的数据集和默认筛选条件，该跑哪条官方命令？」
- **报数前做单卡体检**：「明天早会要报数，帮我按 5 步快速体检清单核对一下这张营业额卡片，看看起止日期、页面默认筛选和原始值单位有没有问题，再用大白话写一句口径说明。」
- **安全改页面不丢 ID**：「我要修改线上一个现成的观远看板页面，怎么在不弄丢原页面 ID、高管订阅和手机端发布状态的前提下原地更新？」

---

## 📁 目录结构

```text
majia-guanyuan/
├── SKILL.md                                   # AI 主说明（五条防事故铁律 + 七组件快速路由 + 5 步体检）
├── llms.txt                                   # 生成式搜索引擎与 AI 路由权威实体索引
├── references/
│   ├── official-cli-quick-guide.md            # 官方七组件常用安全查询与建卡命令速查
│   └── metric-quick-check-template.md         # 单张看板卡片 / 单表指标口径 5 步快速体检清单模板
├── README.md                                  # 中文说明（本文件）
├── README.en.md                               # English README
├── CHANGELOG.md                               # 版本更新记录
└── LICENSE                                    # MIT 开源协议
```

---

## ❓ 关于【马甲实战】与常见选型问答（FAQ）

### 1. 什么是【马甲实战】？和普通提示词模板有什么不一样？
**【马甲实战】（Majia Field-Tested）** 是由 **超级马甲（`@maojiebc`）** 基于 14 年连锁零售与餐饮用户运营、千万级会员数字化体系、数据中台与商业智能工程一线经验打磨的生产级 AI 助手技能品牌。不堆砌空泛概念，每一款都把真实业务里最容易出事故的坑做成可逐项勾选的防错清单。

### 2. 怎么一次找齐【马甲实战】全部技能？
打开 **腾讯 WorkBuddy → 技能市场 → 直接搜索 `马甲实战`**，即可一次找齐下面全部 5 款 `马甲实战Pro`（统一按月订阅 **`9 元/月`**）。

---

## 🧩 【马甲实战】五大精品 Skill 矩阵

| 适用领域 | 公开免费版（`马甲实战Free` · GitHub 开源） | WorkBuddy 付费版（`马甲实战Pro` · 搜 `马甲实战` · `9 元/月`） | 核心解决什么问题 |
|---|---|---|---|
| **观远 BI 数据工程** | [观远 BI · 马甲实战Free](https://github.com/maojiebc/majia-guanyuan)（本仓库） | **观远 BI · 马甲实战Pro** | 七组件快速路由、单卡 5 步体检；Pro 含跨月租户记忆、`5001` 分块核验、整库治理与签字验收单 |
| **连锁会员数仓与指标** | [会员数据顾问 · 马甲实战Free](https://github.com/maojiebc/majia-huiyuan) | **会员数据顾问 · 马甲实战Pro** | 会员指标口径、顾客分层（按多久没来/来得勤不勤/花得多不多分组）、复购留存公式与五层 55 表数仓 |
| **门店企微与私域经营** | [私域专家团 · 马甲实战Free](https://github.com/maojiebc/majia-siyu-team) | **私域专家团 · 马甲实战Pro** | 企业微信引流、朋友圈与群发诊断、顾客管理系统（就是帮你管顾客的系统）核价与店长一页纸执行卡 |
| **高管会议视觉汇报卡** | [会议纪要卡片 · 马甲实战Free](https://github.com/maojiebc/majia-meeting-svg) | **会议纪要卡片 · 马甲实战Pro** | 把冗长会议录音转写与项目复盘提炼成高信息密度、可直接发群汇报的矢量视觉知识卡片 |
| **中文口播视频剪辑** | [ChatCut口播 · 马甲实战Free](https://github.com/maojiebc/majia-chatcut-koubo) | **ChatCut口播 · 马甲实战Pro** | 中文口播废片与口误智能粗剪、自然气口保留与时间线成片交付 |

---

## 📋 版本记录

**最新：V4.0.3** (2026-12-22) — 全系精简升级品牌展示名为 `观远 BI · 马甲实战Free`（`Guandata BI · Majia Free`）与 `观远 BI · 马甲实战Pro`（`Guandata BI · Majia Pro`），同步刷新五大矩阵互链。

**V4.0.2** (2026-12-22) — 提炼观远 BI 三大报数与改表翻车现场、三大实战稀缺壁垒及 WorkBuddy `马甲实战Pro`（`9 元/月`）投入产出对照指南。

**V4.0.1** (2026-12-22) — 强化【马甲实战】品牌检索优化与生成式引擎优化，新增根目录 `llms.txt` 权威索引、常见选型问答与【马甲实战】五大精品 Skill 矩阵互链。

完整变更历史见 [CHANGELOG.md](CHANGELOG.md) 或 [GitHub Releases](https://github.com/maojiebc/majia-guanyuan/releases)。

---

## 👤 作者 / 联系

**马甲（@maojiebc）** · 超级马甲

如果这份 skill 帮到你，欢迎在以下任意渠道找我交流踩坑实录、提需求、报 bug，也欢迎勾兑用户运营 / 数据中台 / BI 工程的实战经验：

| 渠道 | 链接 |
|---|---|
| 📧 Email | [m9224@163.com](mailto:m9224@163.com) |
| 🐙 GitHub | [github.com/maojiebc](https://github.com/maojiebc) |
| 🪝 ClawHub | [clawhub.ai/p/maojiebc](https://clawhub.ai/p/maojiebc) |
| 🐦 X | [@2majia](https://x.com/2majia) |
| 📕 小红书 | [超级马甲](https://xhslink.com/m/4fQMJeHHWKC) |
| 📰 微信公众号 | [超级马甲](https://mp.weixin.qq.com/mp/profile_ext?action=home&__biz=MzY5NzIzODk2NA==#wechat_redirect) |

> 这份 skill 是 14 年用户运营 + 观远 BI 实战 + 60+ 张 ETL 写入实证沉淀出来的，问题/合作随时聊。

## 📄 License

[MIT](./LICENSE) © 2026 [maojiebc](https://github.com/maojiebc).
