# 财源滚滚 (`caiyuan-gungun`) · 全行业商机军师 Agent Plugin / Skill

> 拒绝空想鸡汤，强制商业闭环：**找痛点 → 全行业 6 大板块发散 → 4 套财务模型代码算死账 → 红蓝对抗排雷 → 7 天最小成本试单 → 生态技能联动出成品**。

---

## 核心特性

1. **全行业 6 大经济板块无死角覆盖（渐进式按需加载，省 Token）**
   - `industries-index.md`：全行业总索引 + 产业链 4 环节（上游供给 / 中游履约与工具 / 下游获客与渠道 / 衍生复购）跨界映射矩阵
   - 6 大独立板块分卷：数字 AI 与技术、电商跨境与制造供应链、本地生活与实体门店、B2B 企服与政企工程、教育考证与大健康/银发母婴、内容文创/农林牧渔与冷门圈层
2. **6 大标准化工作模式**
   - `radar`（全行业雷达挖矿） / `expand`（全行业点子裂变） / `teardown`（竞品逆向拆解） / `audit`（代码算死账 + 红蓝对抗排雷） / `launch`（7 天 MVP 落地包） / `orchestrate`（跨技能联动出物料）
3. **4 个零外部依赖 Python 脚本（纯标准库，跨平台即用）**
   - `roi_calculator.py`：内置 **4 套全行业财务模型**（`light_service` 轻资产 / `ecommerce_pod` 电商贸易 / `offline_store` 实体门店 / `b2b_project` B2B 撮合），保守/中性/乐观三档测算
   - `opportunity_scorer.py`：五维加权评分 + 3 套场景权重（`side_hustle` / `entity_biz` / `b2b_scale`）+ 全行业合规红线一票否决（`REJECTED`）
   - `probe_env.py`：可插拔 GitHub 开源底座探针（自动识别 `TrendRadar`、`Crawl4AI`、`Scrapling`、`AKShare`、`changedetection.io` 等，缺失无感降级）
   - `fetch_page.py`：统一竞品网页抓取器（`Crawl4AI → Jina Reader → urllib` 自动降级）
4. **三道人工门控（Human-in-the-Loop）**
   - **Gate 1**：方向拍板确认；**Gate 2**：资金预算与行业特许资质核对；**Gate 3**：对外发布/上架完整预览确认。

---

## 目录结构

```text
caiyuan-gungun/
├── plugin.json                              # Antigravity 插件元数据
├── agents/
│   └── caiyuan-gungun.md                    # @caiyuan-gungun 快捷 Agent 定义
└── skills/caiyuan-gungun/
    ├── SKILL.md                             # 中枢大脑（路由、门控、按需加载、红蓝排雷）
    ├── references/                          # 1 总索引 + 6 大行业分卷 + 4 通用实战与合规红线库
    ├── scripts/                             # 4 个纯标准库 Python 定量与取证脚本
    └── templates/                           # 3 套标准化交付模板（蓝图 / 拆解 / 7天MVP）
```

---

## 快速安装

### 方式 1：作为 Antigravity 插件安装（含 `@caiyuan-gungun` 快捷召唤）

```bash
git clone https://github.com/Guo-1988333/caiyuan-gungun.git ~/.gemini/config/plugins/caiyuan-gungun
```

安装后在任意对话中直接输入 `@caiyuan-gungun` 即可调用。

### 方式 2：作为通用 Agent Skill 安装（Claude Code / Cursor / Codex / OpenCode 等）

只需将 `skills/caiyuan-gungun/` 目录复制到对应工具的 Skills 目录（例如 `~/.agents/skills/caiyuan-gungun/` 或 `~/.claude/skills/caiyuan-gungun/`）即可通用。

---

## 快速上手示例

```text
@caiyuan-gungun 帮我扫一下最近宠物经济/本地生活/AI工具里有哪些有真实付费信号的小商机
@caiyuan-gungun 我手里有【你的行业/资源/技能】，帮我按全行业6大板块裂变15条变现路径并打分排TOP 3
@caiyuan-gungun 帮我算一下开一家8万投入社区小店 vs 轻资产上门服务的保守/中性/乐观三档死账并做红蓝对抗排雷
@caiyuan-gungun 就选第1条路线，给我出7天最小成本试单执行包
```

---

## License

MIT
