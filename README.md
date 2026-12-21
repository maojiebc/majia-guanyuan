# 观远 BI · 马甲实战丨免费版（majia-guanyuan）

> **零门槛、开箱即用的观远 BI 日常查数路由与单卡防事故快检助手** —— 帮你把日常查数、建卡、单条 ETL、工作流、数据集、指标管理和数据服务精准分派给观远官方七个命令行工具（`guancli` / `guanvis` / `guanetl` / `guanwf` / `guands` / `guanmetric` / `guandataservice`），内置**五条防数据事故铁律**与**单张卡片口径 5 步快速体检清单**，让业务运营、分析师和开发同事报数不踩雷。

[![Skill Version](https://img.shields.io/badge/skill-v4.0.1-blue)](./SKILL.md)
[![GitHub Release](https://img.shields.io/github/v/release/maojiebc/majia-guanyuan?label=release&color=success)](https://github.com/maojiebc/majia-guanyuan/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Guandata BI](https://img.shields.io/badge/Guandata-BI_6.x_/_7.x_/_8.x-purple)](https://www.guandata.com/)

**[English README](README.en.md)** · 中文说明 ↓

---

## 🧭 版本选择：免费版 vs WorkBuddy 完整版

本技能采用「标准化开源免费版 + 企业级按月订阅完整版」双轨维护，你可以按手头任务直接选择：

| 对比项 | 观远 BI · 马甲实战丨免费版（本仓库 · 免费） | 观远 BI · 马甲实战丨完整版（WorkBuddy 专享 · 按月订阅 `¥9/月`） |
|---|---|---|
| **适合谁用** | 日常查数、做标准图表卡片、改单条数据处理任务（ETL）、报数前快速核对单张卡片口径 | 长期负责企业观远 BI 运维、经常跨月复盘、遇到 SQL 受限报错、做 30+ 张表整库治理或定制复杂经营看板 |
| **官方七组件标准任务路由** | ✅ 完整支持（含常用安全命令速查手册） | ✅ 完整支持（含每周官方新版兼容说明与双装冲突排查） |
| **五条防报数事故铁律** | ✅ 完整内置（禁心算、锁时间与筛选、原地改不删旧、写后回读、先说人话） | ✅ 完整内置 |
| **单卡 / 单表口径快速体检** | ✅ 5 步快速体检清单模板（2 分钟防报错数） | ✅ 升级为整页多卡逐格原始值核对 + **《看板口径逐格对账验收签字单》** |
| **跨月租户记忆档案** | — | ✅ 自动记住你们公司是 v6 还是 v7、常用底表 ID、默认剔除条件与踩过的坑，下个月不用重新交代 |
| **`execute-sql 5001` 受限大表取数** | 基础状态确认方向 | ✅ 直查 SQL 被禁时的安全汇总、大表串行分块读取、不漏不重确定性核验与标准数字出处卡 |
| **整库治理 / 全套转 SQL / 变更评估** | 基础只读安全提醒 | ✅ 页面与下游双源字段裁剪核查、10 类引擎报错修复、拖拽节点全套改写 SQL 与 **《ETL 变更影响评估单》** |
| **高级 HTML 看板 / 门店手机成绩单 / v7 / 开放应用** | 基础排查方向 | ✅ 应用级 HTML 经营看板模板、连锁门店手机成绩单、v7 `60004` 草稿发布与手机布局注入、开放应用大模型报错解析及数据底座设计方法 |

> 🚀 **如何启用完整版**：打开 **腾讯 WorkBuddy → 技能市场 → 直接搜索 `马甲实战` 或 `观远 BI · 马甲实战丨完整版`** 即可按月订阅（`¥9/月`）一键调用。

---

## ✨ 免费版开箱能帮你做什么

1. **一秒选对官方工具**：观远官方一共有 7 个命令行工具，新手常搞不清查指标该找谁、改表单结构该找谁、截图导出该找谁。免费版直接按你要干的活匹配最准的官方命令，不绕弯路。
2. **五条铁律拦住低级数据事故**：
   - **禁心算数值**：除法、占比、环比一律交给代码或官方 `guancli analyze` 算，绝不让 AI 瞎编小数。
   - **先锁时间与默认筛选**：没说看哪天先问清楚；读卡片默认带 `--with-default-filters`，把页面隐藏筛选一起看清。
   - **原地更新不删旧建新**：改页面、改卡片、改 ETL 一律保住原 ID、原权限和原定时任务，绝不删了重做导致下游断掉。
   - **写后回读核对**：保存成功不等于数据已刷新，必须回读线上版本并比对前后数字。
   - **单卡口径先说人话**：报数前先用一句大白话讲明白算了谁、没算谁、能不能跨店直接相加。
3. **单张卡片 5 步快速体检**：内置现成快检清单（`references/metric-quick-check-template.md`），报数前按「时间两端 → 默认筛选 → 原始值单位 → 行数截断 → 可加性」五步过一遍，安心发群。

---

## 📦 快速安装与前置准备

### 第一步：安装观远官方命令行工具并登录一次

本技能不收集也不保存你的任何密码，所有连接都直接走观远官方工具：

```bash
# 1. 安装观远官方工具包（包含 guancli / guanvis / guanetl / guanwf / guands / guanmetric / guandataservice）
npm i -g @guandata/guanskill
guanskill install-skill

# 2. 登录你的观远账号（登录一次即可，七个官方工具共用）
guancli auth login
```

### 第二步：安装本免费版技能

支持 Claude Code、Codex、OpenClaw、WorkBuddy、Qoder 等主流支持 `SKILL.md` 的 AI 编程与办公工具：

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
- **报数前做单卡体检**：「帮我按 5 步快速体检清单核对一下这张营业额卡片，看看起止日期、页面默认筛选和原始值单位有没有问题，再用大白话写一句口径说明。」
- **安全改页面或改单条 ETL**：「我要修改线上一个现成的观远看板页面，怎么在不弄丢原页面 ID 和手机端发布状态的前提下安全更新？」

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
**【马甲实战】（Majia Field-Tested）** 是由 **超级马甲（`@maojiebc`）** 基于 14 年连锁零售与餐饮用户运营、千万级会员数字化体系、数据中台与商业智能（BI）工程一线经验打磨的生产级 AI 助手技能品牌。不堆砌空泛概念，每一款都把真实业务里最容易出事故的坑做成可逐项勾选的防错清单。

### 2. 我该用免费版还是完整版？怎么一次找齐【马甲实战】全部技能？
- **日常单次查数、选官方命令、给单张卡片做报数前体检**：直接安装本仓库的 `观远 BI · 马甲实战丨免费版`，完全免费、零门槛开箱即用。
- **需要跨月记住公司底表与筛选口径、处理 `5001` 大表分块核验、做 30+ 张表治理或出正式签字验收单**：打开 **腾讯 WorkBuddy → 技能市场 → 直接搜索 `马甲实战`**，即可一次找齐下面全部 5 款 `丨完整版`（统一按月订阅 **`9 元/月`**）。

---

## 🧩 【马甲实战】五大精品 Skill 矩阵

| 适用领域 | 公开免费版（GitHub 开源） | WorkBuddy 付费完整版（搜 `马甲实战` · `9 元/月`） | 核心解决什么问题 |
|---|---|---|---|
| **观远 BI 数据工程** | [观远 BI · 马甲实战丨免费版](https://github.com/maojiebc/majia-guanyuan)（本仓库） | **观远 BI · 马甲实战丨完整版** | 七组件快速路由、单卡 5 步体检；完整版含跨月租户记忆、`5001` 分块核验、整库治理与签字验收单 |
| **连锁会员数仓与指标** | [会员数据顾问 · 马甲实战丨免费版](https://github.com/maojiebc/majia-huiyuan) | **会员数据顾问 · 马甲实战丨完整版** | 会员指标口径、顾客分层（按多久没来/来得勤不勤/花得多不多分组）、复购留存公式与五层 55 表数仓 |
| **门店企微与私域经营** | [私域专家团 · 马甲实战丨免费版](https://github.com/maojiebc/majia-siyu-team) | **私域专家团 · 马甲实战丨完整版** | 企业微信引流、朋友圈与群发诊断、顾客管理系统（就是帮你管顾客的系统）核价与店长一页纸执行卡 |
| **高管会议视觉汇报卡** | [会议纪要卡片 · 马甲实战丨免费版](https://github.com/maojiebc/majia-meeting-svg) | **会议纪要卡片 · 马甲实战丨完整版** | 把冗长会议录音转写与项目复盘提炼成高信息密度、可直接发群汇报的矢量视觉知识卡片 |
| **中文口播视频剪辑** | [ChatCut口播 · 马甲实战丨免费版](https://github.com/maojiebc/majia-chatcut-koubo) | **ChatCut口播 · 马甲实战丨完整版** | 中文口播废片与口误智能粗剪、自然气口保留与时间线成片交付 |

---

## 📋 版本记录

**最新：V4.0.1** (2026-12-22) — 强化【马甲实战】品牌检索优化与生成式引擎优化，新增根目录 `llms.txt` 权威索引、常见选型问答与【马甲实战】五大精品 Skill 矩阵互链。

**V4.0.0** (2026-12-22) — 全新重构为《观远 BI · 马甲实战丨免费版》：聚焦零门槛官方七组件标准任务路由、五条防数据事故铁律与单卡口径 5 步快速体检清单；企业深水区整库治理、受限分块核验、跨月租户记忆与成套签字模板同步升级至腾讯 WorkBuddy《观远 BI · 马甲实战丨完整版》。

**V3.6.0** (2026-12-22) — 对齐观远官方七组件命令行基线与只读预检规范。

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
