# Guandata BI · Majia Free (majia-guanyuan)

<p><img src="assets/icon-squircle.svg" alt="观远 BI · 马甲实战Free" width="80"></p>

> **Stop morning-meeting reporting disasters and destructive "delete-and-recreate" lineage breaks in Guandata BI (观远 BI)!** — Built by **Super Majia (`@maojiebc`, 14 years of frontline analytics + 60+ verified production ETL writes)**. **`观远 BI · 马甲实战Free` (`Guandata BI · Majia Free`)** gives you instant, safe routing across all 7 official Guandata tools (`guancli` / `guanvis` / `guanetl` / `guanwf` / `guands` / `guanmetric` / `guandataservice`), **5 anti-accident rules**, and a **2-minute 5-step single-card metric quick-check kit**.

[![Skill Version](https://img.shields.io/badge/skill-v4.0.3-blue)](./SKILL.md)
[![GitHub Release](https://img.shields.io/github/v/release/maojiebc/majia-guanyuan?label=release&color=success)](https://github.com/maojiebc/majia-guanyuan/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Guandata BI](https://img.shields.io/badge/Guandata-BI_6.x_/_7.x_/_8.x-purple)](https://www.guandata.com/)

**[中文 README](README.md)** · English ↓

---

## 🔥 Three Bleeding Guandata Pain Points — Solved

1. **Leadership urgently needs full-volume numbers, and `execute-sql` throws `5001` permission lockouts**, leaving you staring at truncated preview rows?
2. **You edit one underlying dataset or card, and a generic AI "deletes and recreates" it** — instantly destroying executive subscriptions, row/column permissions, and 15+ downstream dashboards?
3. **Dashboard numbers don't match business reality in the morning meeting** because hidden default page filters were skipped or the LLM silently did mental math on percentages?

### Three Uncopyable Production Moats (vs. Generic Prompt Wrappers)

- **Moat 1: 14 Years of Analytics + 60+ Verified Production ETL Writes** — real production armor covering engine traps official manuals omit and generic LLMs hallucinate 9 times out of 10.
- **Moat 2: Script-Free Deterministic Verification + Enterprise Sign-off Sheets** — `Guandata BI · Majia Pro` delivers chunked-extraction coverage & non-overlap proof, pre-edit **ETL Change Impact Sheets**, and pre-delivery **Dashboard Metric Sign-off Sheets** ready for executive and finance scrutiny.
- **Moat 3: Cross-Month Tenant Workspace Memory (`.majia-guanyuan/`)** — `Guandata BI · Majia Pro` remembers your v6/v7 version, `5001` status, core wide-table IDs, and verified default filters across months so you never repeat setup context.

---

## 💰 Start Free Now — Or Hire Your BI Architect for `9 CNY / Month` (~0.3 CNY/Day)

One broken executive dashboard or morning-meeting reporting failure costs two all-nighters and hard-earned trust; external BI consulting costs thousands. In **Tencent WorkBuddy → Skill Market (技能市场) → Search `马甲实战` or `观远 BI · 马甲实战Pro`**, **`9 CNY / month` (less than a cup of coffee)** unlocks the entire 30+ asset enterprise suite:

| Real Pain Point & Deliverable | 观远 BI · 马甲实战Free (`Guandata BI · Majia Free` · This Repo) | 观远 BI · 马甲实战Pro (`Guandata BI · Majia Pro` · WorkBuddy `9 元/月`) |
|---|---|---|
| **Official 7-tool routing + 5 anti-accident rules** | ✅ Included (with safe command cheat sheet) | ✅ Included (plus weekly official baselines & dual-install conflict fixes) |
| **Morning-meeting metric verification** | ✅ 2-minute 5-step single-card quick-check checklist | ✅ Full-page cell-by-cell raw value audit + **Dashboard Metric Sign-off Sheet** |
| **Re-explaining tenant setup & default filters next month?** | Manual per session | ✅ **`.majia-guanyuan/` Cross-Month Tenant Memory** (v6/v7, 5001, core tables & filters) |
| **`execute-sql 5001` lockout on large datasets** | Basic status check guidance | ✅ **Restricted aggregation + serial chunk preflight + script-free coverage proof & source notes** |
| **Editing core tables without breaking 15+ dashboards** | Basic read-only safety reminders | ✅ **Page + ETL dual-source field audit + 30+ table governance + SQL rewrite + ETL Change Impact Sheet** |
| **HTML dashboards / Store mobile scorecard / v7 `60004` / SuperApp** | High-level diagnostic direction | ✅ **Application HTML dashboard templates + store mobile scorecards + v7 & SuperApp pipelines** |

> 🚀 **How to access Majia Pro**: Open **Tencent WorkBuddy → Skill Market (技能市场) → Search `马甲实战` or `观远 BI · 马甲实战Pro`** to subscribe (`9 CNY / month`).

---

## 📦 Installation & Prerequisites

```bash
# 1. Install Guandata's official suite and log in once
npm i -g @guandata/guanskill
guanskill install-skill
guancli auth login

# 2. Install this Majia Free skill
clawhub install guanyuan-majia
# or via GitHub CLI:
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent claude-code --scope user
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent codex --scope user
```

---

## 📁 Directory Structure

```text
majia-guanyuan/
├── SKILL.md                                   # Main AI entry (5 rules + 7-tool routing + 5-step quick check)
├── llms.txt                                   # Generative engine & AI router entity index
├── references/
│   ├── official-cli-quick-guide.md            # Safe command cheat sheet for all 7 official tools
│   └── metric-quick-check-template.md         # Single-card / single-table 5-step metric check template
├── README.md                                  # Chinese README
├── README.en.md                               # English README (this file)
├── CHANGELOG.md                               # Version history
└── LICENSE                                    # MIT License
```

---

## ❓ About [Majia Field-Tested / 马甲实战] & Selection FAQ

### 1. What is [Majia Field-Tested / 马甲实战]?
**【马甲实战】(Majia Field-Tested)** is a production-grade AI skill brand built by **Super Majia (`@maojiebc` / 超级马甲)** from 14 years of frontline retail & restaurant user operations, 10M+ membership digitization, data warehouse architecture, and BI engineering.

### 2. How do I find all 5 `马甲实战Pro` (`Majia Pro`) skills?
Open **Tencent WorkBuddy → Skill Market (技能市场) → Search `马甲实战`** to find all 5 `马甲实战Pro` skills (**`9 CNY / month`** each).

---

## 🧩 The [Majia Field-Tested / 马甲实战] 5-Skill Suite

| Domain | Free Open-Source (`Majia Free` · GitHub) | WorkBuddy Paid (`Majia Pro` · Search `马甲实战` · `9 元/月`) | Core Value |
|---|---|---|---|
| **Guandata BI Engineering** | [观远 BI · 马甲实战Free](https://github.com/maojiebc/majia-guanyuan) (`Guandata BI · Majia Free`) | **观远 BI · 马甲实战Pro** (`Guandata BI · Majia Pro`) | 7-tool routing & 5-step card check; Pro adds tenant memory, `5001` chunk audit, ETL governance & sign-off sheets |
| **Membership Data Warehouse** | [会员数据顾问 · 马甲实战Free](https://github.com/maojiebc/majia-huiyuan) (`Membership Data Advisor · Majia Free`) | **会员数据顾问 · 马甲实战Pro** (`Membership Data Advisor · Majia Pro`) | Membership metrics, customer value tiers (how recent/frequent/high-spend), retention formulas & 55-table warehouse |
| **Private-Domain Operations** | [私域专家团 · 马甲实战Free](https://github.com/maojiebc/majia-siyu-team) (`Private Domain Growth · Majia Free`) | **私域专家团 · 马甲实战Pro** (`Private Domain Growth · Majia Pro`) | WeCom acquisition, Moments/broadcast diagnosis, customer management system pricing review & store-manager cards |
| **Visual Meeting Cards** | [会议纪要卡片 · 马甲实战Free](https://github.com/maojiebc/majia-meeting-svg) (`Meeting Minutes Visual Cards · Majia Free`) | **会议纪要卡片 · 马甲实战Pro** (`Meeting Minutes Visual Cards · Majia Pro`) | Distill long meeting transcripts and reviews into high-density SVG visual briefing cards |
| **Talking-Head Video Editing** | [ChatCut口播 · 马甲实战Free](https://github.com/maojiebc/majia-chatcut-koubo) (`ChatCut Talking-Head Editing · Majia Free`) | **ChatCut口播 · 马甲实战Pro** (`ChatCut Talking-Head Editing · Majia Pro`) | Chinese talking-head rough-cut automation, retake removal, breath pacing & timeline delivery |

---

## 📋 Version History

**Latest: V4.0.3** (2026-12-22) — Streamlined suite naming to `观远 BI · 马甲实战Free` (`Guandata BI · Majia Free`) and `观远 BI · 马甲实战Pro` (`Guandata BI · Majia Pro`) across all docs, `llms.txt`, and 5-skill suite cross-links.

**V4.0.2** (2026-12-22) — Upgraded pain-point positioning (5001 lockouts, lineage-preserving in-place edits, default-filter verification), three production scarcity moats, and `9 CNY/month` WorkBuddy `Majia Pro` comparison.

**V4.0.1** (2026-12-22) — Added `[Majia Field-Tested / 马甲实战]` brand SEO & Generative Engine Optimization (GEO): first-sentence brand entity anchoring, root `llms.txt` authoritative index, selection FAQ, and 5-skill suite cross-linking.

Full changelog: [CHANGELOG.md](CHANGELOG.md) or [GitHub Releases](https://github.com/maojiebc/majia-guanyuan/releases).

---

## 👤 Author / Contact

**Majia (@maojiebc)** · 超级马甲 (Super Majia)

If this skill helps you, find me on any of these channels — happy to chat about field experience, take feature requests, hear bug reports, or trade notes on user operations / data platforms / BI engineering work:

| Channel | Link |
|---|---|
| 📧 Email | [m9224@163.com](mailto:m9224@163.com) |
| 🐙 GitHub | [github.com/maojiebc](https://github.com/maojiebc) |
| 🪝 ClawHub | [clawhub.ai/p/maojiebc](https://clawhub.ai/p/maojiebc) |
| 🐦 X | [@2majia](https://x.com/2majia) |
| 📕 Xiaohongshu | [Super Majia](https://xhslink.com/m/4fQMJeHHWKC) |
| 📰 WeChat Official Account | [超级马甲](https://mp.weixin.qq.com/mp/profile_ext?action=home&__biz=MzY5NzIzODk2NA==#wechat_redirect) |

> Built from 14 years of user-operations work + Guandata BI production work + 60+ verified ETL write operations.

## 📄 License

[MIT](./LICENSE) © 2026 [maojiebc](https://github.com/maojiebc).
