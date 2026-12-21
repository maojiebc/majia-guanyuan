# Guandata BI · Majia Free Edition (majia-guanyuan)

> **Zero-threshold daily routing and anti-accident metric quick-check skill for Guandata BI (观远 BI)** — routes standard queries, card building, single-ETL edits, workflows, datasets, metrics, and data services cleanly to Guandata's official 7 command-line tools (`guancli` / `guanvis` / `guanetl` / `guanwf` / `guands` / `guanmetric` / `guandataservice`), paired with **5 anti-accident rules** and a **5-step single-card metric check checklist**.

[![Skill Version](https://img.shields.io/badge/skill-v4.0.0-blue)](./SKILL.md)
[![GitHub Release](https://img.shields.io/github/v/release/maojiebc/majia-guanyuan?label=release&color=success)](https://github.com/maojiebc/majia-guanyuan/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](./LICENSE)
[![Guandata BI](https://img.shields.io/badge/Guandata-BI_6.x_/_7.x_/_8.x-purple)](https://www.guandata.com/)

**[中文 README](README.md)** · English ↓

---

## 🧭 Edition Comparison: Free Edition vs WorkBuddy Full Edition

| Capability | 观远 BI · 马甲实战丨免费版 (Free Edition · Open Source) | 观远 BI · 马甲实战丨完整版 (WorkBuddy Exclusive · Monthly `¥9/月`) |
|---|---|---|
| **Best for** | Everyday data queries, standard chart cards, single-ETL edits, quick single-card metric checks before reporting | Ongoing enterprise BI operations, cross-month reviews, restricted SQL environments, 30+ table ETL governance, custom HTML dashboards |
| **Official 7-tool standard routing** | ✅ Included (with safe command cheat sheet) | ✅ Included (plus weekly official version baselines & dual-install conflict fixes) |
| **5 anti-accident reporting rules** | ✅ Included | ✅ Included |
| **Metric accuracy check** | ✅ 5-step single-card quick check checklist | ✅ Full-page cell-by-cell raw value audit + **Dashboard Metric Sign-off Sheet** |
| **Cross-session tenant workspace memory** | — | ✅ `.majia-guanyuan/tenant-profile.json` remembers BI v6/v7 version, 5001 status, core datasets & default filters across months |
| **`execute-sql 5001` chunked extraction** | Basic status check guidance | ✅ Restricted aggregation, serial chunked extraction preflight, script-free deterministic coverage verification & source notes |
| **30+ table ETL governance & SmartETL rewrite** | Basic read-only safety reminders | ✅ Page + ETL dual-source field audit, 10-category engine error fixes, full-chain SQL rewrite & **ETL Change Impact Sheet** |
| **HTML dashboards / Store mobile scorecard / v7 / SuperApp** | High-level diagnostic direction | ✅ Application HTML dashboard templates, store mobile scorecards, v7 `60004` & `phoneLayout` pipeline, SuperApp LLM bridge & AI-native ADS design |

> 🚀 **How to access the Full Edition**: Open **Tencent WorkBuddy → Skill Market (技能市场) → Search `观远 BI · 马甲实战丨完整版`** to subscribe (`¥9/月`).

---

## ✨ What the Free Edition Gives You Out of the Box

1. **Fast routing across all 7 official Guandata tools**: `guancli` (read-only queries, metrics & local math), `guanvis` (cards, pages, publish status & screenshots), `guanetl` (single-ETL edit/lint/preview/save), `guanwf` (workflows & dataflows), `guands` (connectors, dataset imports & form schemas), `guanmetric` (metric definitions & Excel template precheck), and `guandataservice` (data service spaces, functions & webhooks).
2. **Five anti-accident rules**:
   - **No mental math**: always use deterministic code or `guancli analyze` for totals, percentages, and period-over-period rates.
   - **Lock dates and default filters first**: ask when dates are unspecified; pass `--with-default-filters` when previewing dashboard cards.
   - **Update in place, never delete-and-recreate**: preserve resource IDs, permissions, schedules, and downstream references.
   - **Read back after saving**: HTTP 200 is not proof of refreshed data; always read back definitions and compare key numbers.
   - **Explain metrics in plain language**: state clearly what is included, what is excluded, the exact date range, and whether rows can be summed directly.
3. **5-step single-card quick check**: a ready-to-use checklist (`references/metric-quick-check-template.md`) covering both date endpoints, default page filters, `raw` vs display units, preview row truncation limits, and additivity rules.

---

## 📦 Installation & Prerequisites

### Step 1: Install Guandata's official command-line suite and log in once

```bash
npm i -g @guandata/guanskill
guanskill install-skill
guancli auth login
```

### Step 2: Install this Free Edition skill

```bash
# Via ClawHub
clawhub install guanyuan-majia

# Via GitHub CLI
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent claude-code --scope user
gh skill install maojiebc/majia-guanyuan majia-guanyuan --agent codex --scope user

# Or clone directly
git clone https://github.com/maojiebc/majia-guanyuan.git ~/.claude/skills/majia-guanyuan
```

---

## 📁 Directory Structure

```text
majia-guanyuan/
├── SKILL.md                                   # Main AI entry (5 rules + 7-tool routing + 5-step quick check)
├── references/
│   ├── official-cli-quick-guide.md            # Safe command cheat sheet for all 7 official tools
│   └── metric-quick-check-template.md         # Single-card / single-table 5-step metric check template
├── README.md                                  # Chinese README
├── README.en.md                               # English README (this file)
├── CHANGELOG.md                               # Version history
└── LICENSE                                    # MIT License
```

---

## 📋 Version History

**Latest: V4.0.0** (2026-12-22) — Refactored into `观远 BI · 马甲实战丨免费版` (Free Edition): standardized zero-threshold routing for all 7 official Guandata tools, 5 anti-accident rules, and a 5-step single-card metric quick-check checklist, with enterprise deep-water workflows available in Tencent WorkBuddy (`观远 BI · 马甲实战丨完整版`).

**V3.6.0** (2026-12-22) — Aligned with the official 7-component Guandata baseline and read-only preflight checks.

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
