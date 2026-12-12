# 全行业商机情报源雷达与 GitHub 开源底座 (`source-radars.md`)

> 用途：供 `radar`、`teardown`、`audit` 模式精准定位真实交易信号与痛点抱怨区，绝不瞎编。

---

## 一、全行业 6 类核心商机矿区（去“真实掏钱”和“真实抱怨”的地方）

### 1. 真金白银成交平台（C 端与电商验证最准）
- **闲鱼**：搜“代做 / 定制 / 整理 / 模板 / 远程 / 维修 / 二手”，按**想要数/近期成交**筛客单价 5～199 元、零物流或手工机械回复的链接。
- **淘宝 / 拼多多 / 抖店**：看销量高但**中差评骂得凶**的商品（差评 = 市场缺口）；看界面粗糙但依然付费率高的老旧虚拟工具。
- **小红书（搜索框 + 评论区）**：搜 **“求一个 / 有没有替代 / 太麻烦了 / 太贵了 / 避坑 / 蹲链接”**，同一痛点下几十人追问即现成刚需。

### 2. 实体与本地生活矿区（板块 3 / 5 / 6）
- **大众点评 / 美团中差评区**：看同城餐饮、美业、宠物店、家政、民宿、汽修高频吐槽点（不透明、加价、环境差、等位久）。
- **小区业主群 / 本地生活微信群 / 58 同城**：统计高频求助（上门喂猫、靠谱空调清洗、闲置转让、接送陪诊）。

### 3. 供应链、制造与 B2B 矿区（板块 2 / 4）
- **1688 热搜榜 / 义乌购 / 抖音电商罗盘 / 亚马逊 Best Sellers**：看起量新品类，挖掘配套视觉、包装、脚本、一件代发与小配件商机。
- **G2 / Capterra / 知乎贴吧企业软件差评区**：ERP、财务、教培、物流软件被骂惨的单个小功能，单拎出来做成轻工具就能收费。
- **中国政府采购网 / 各地公共资源交易平台 / BOSS 直聘 / 猪八戒 / Fiverr / Upwork**：统计不同企业反复发布的同类外包小需求。

### 4. 海外风向标（找时间差与赚外汇）
- **Product Hunt**：全球每日新工具榜，找解决单一痛点的 AI / 效率小工具做国内微信/小红书版本。
- **Reddit**：重点看 `r/SomebodyMakeThis`、`r/SideProject`、`r/SaaS` 及各垂直行业板块真实吐槽。
- **Etsy / Gumroad / Indie Hackers / X (`#buildinpublic`)**：看海外数字下载品高溢价品类与独立开发者真实 MRR 复盘。

### 5. 技术开源与行业数据矿区
- **GitHub Trending & 商机聚合库**：
  - 综合赚钱与一人公司：`itgoyo/awesome-make-money`、`easychen/howto-make-more-money`、`chen103226/awesome-one-person-company`
  - AI 变现：`XiaomingX/ai-money-maker-handbook`、`bleedline/aimoneyhunter`
  - 商业点子与独立开发：`bigideas-db/awesome-business-ideas`、`johackim/awesome-indiehackers`、`Yalin000/Chinese-independent-developer`、`weijunext/indie-hacker-tools`
- **需求规模验证**：微信指数、百度指数、巨量算数、5118 长尾词、国家统计局/行业协会白皮书。

---

## 二、可插拔 GitHub 开源底座（先探针，有则用、无则无感降级）

执行 `python scripts/probe_env.py` 检测当前本机可用增强能力：

| 开源项目 | 赋能方向 | 接入形态 | 未安装时的自动降级方案 |
| :--- | :--- | :--- | :--- |
| `sansan0/TrendRadar` | 35+ 平台全网热搜 + RSS + AI 过滤 | MCP / 脚本 | `search_web` + `last30days` |
| `DIYgod/RSSHub` | 全行业门户、招投标、PH、Reddit 转 RSS | RSS 源 | `search_web` 站内搜索 |
| `unclecode/crawl4ai` | 网页高精度转 LLM Markdown | Python (`fetch_page.py`) | `Jina Reader` (`r.jina.ai`) |
| `D4Vinci/Scrapling` / `firecrawl/firecrawl` | 抗改版抓取 / 整站抓取 | Python / MCP | `Crawl4AI` → `Jina Reader` → `browser` |
| `akfamily/akshare` (+ AKTools) | 国内宏观/行业景气/大宗商品/农产品价格 | Python / MCP | `search_web` + 标 `[待人工核验]` |
| `dgtlmoon/changedetection.io` | 竞品价格、上新、招标页长期变动盯盘 | 自托管 + MCP | 手动触发 `teardown` 复查 |

---

## 三、精准检索关键词模板（`search_web` / 人工核验速查）

- **找痛点**：`"<行业词>" ("太麻烦了" OR "避坑" OR "求推荐工具" OR "有没有替代") site:xiaohongshu.com OR site:zhihu.com`
- **找付费先例**：`"<行业/技能词>" ("代做" OR "定制" OR "报价" OR "模板") ("闲鱼" OR "淘宝" OR "Etsy")`
- **找海外时间差**：`"<niche>" ("SomebodyMakeThis" OR "willing to pay" OR "MRR") site:reddit.com OR site:indiehackers.com`
- **查行业资质**：`"<细分行业>" ("经营许可证" OR "备案" OR "资质要求" OR "违禁词") 2025 OR 2026`
