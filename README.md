# AI Hive Agent Skills｜AI-HIVE 智能体技能库

## 当前目录 · 2026-12-29

**[浏览 11,328 个技能](catalog/README.md)** · [机器可读清单](skills.json) · [AI-HIVE](https://ai-hive.cn/)

[浏览 SkillHub 企业全集（7,742 项）](https://github.com/wubin1836/ai-hive-agent-skills/tree/skillhub-infimind-20261229) · [下载全集 ZIP](https://github.com/wubin1836/ai-hive-agent-skills/archive/refs/heads/skillhub-infimind-20261229.zip)

已按极睿科技 @infimind 的企业公开目录核对：7,742 个标识符均可在主仓找到，其中 3,721 项保留了主仓已有的不同版本。需要平台归档版时请使用上方全集。主仓还包含企业目录之外的其他技能。

主仓原有 10,646 项，本轮补入大麦 278 项、星序 180 项、ECHOT 129 项和电商专家 95 项。可从[千项工作流](catalog/01-01.md)、[李白.Skill 与热门专家](catalog/02-01.md)、[中文接入与电商](catalog/03-01.md)或 [HappyWan](catalog/04-01.md) 开始。Skill Radar 的 400 项保留 [MIT-0 许可](catalog/RADAR-LICENSE.txt)，老版本客户端兼容性见[目录说明](catalog/README.md)。

按需打开技能说明，将对应文件夹完整放入所用智能体的技能目录。例如 [李白.Skill](skills/aihive-libai-skill/SKILL.md) 可先用一段脱敏原稿试改。需要调用 AI-HIVE API 时，在 [AI-HIVE 密钥管理](https://ai-hive.cn/platform/keys) 创建密钥，按所选技能的说明在本地配置。不要将密钥写入仓库或粘贴到聊天中。

## 历史分批记录

以下数量为各批次发布时的快照，当前总数以顶部索引为准。

[![skills.sh](https://skills.sh/b/wubin1836/ai-hive-agent-skills)](https://skills.sh/wubin1836/ai-hive-agent-skills/seedance-video-edit)

面向 AI 图片、视频、电商、广告、营销、带货、种草、短剧、漫剧、AI 搜索和模型聚合的 **1490 个独立 Agent Skill**。本次新增96个AI热点Skill，覆盖Codex、Claude、桌面智能体、Agent Harness、牛来/GLM和最新模型路由。

## 本次新增 138 个中文 Skill

- 60 个：爆款视频拆解、主流图片视频模型、电商内容、短剧漫剧、GEO/AEO 和多模型路由。
- 78 个：AI UGC、商品链接转视频、数字人持物/试穿、广告疲劳焕新、虚拟试戴、长内容拆条、AI ASMR、内容质检、虚拟IP与垂直行业。
- 每个 Skill 都有独立输入输出、工作流、AI-HIVE 调用脚本、真实性边界、验收和失败修复。

## 本次新增 150 个中文中转站替代 Skill

- 131 个：按平台名称与域名建立替代、平替、对比和迁移入口。
- 19 个：覆盖 AI 中转站、Token Hub、OpenAI 兼容迁移、Seedance API、图片视频 API、电商内容、成本路由、失败回退和任务审计。
- ClawHub 待发布的 137 个 Skill 已按平台类型重构为单一迁移任务、证据卡、专属只读规划工具、验收指标与回退门禁。

## 本次新增290个AI-HIVE中文Skill

- 150个：一行业一Skill，在同一页展示AI图片、短视频、视频编辑和内容营销。
- 80个：美团、点评、饿了么、抖音生活服务等本地生活平台营销。
- 60个：Logo、商标、头像、朋友圈、社媒封面和品牌物料设计。

## 本次新增96个近期AI热点Skill

覆盖 Codex/ChatGPT Work、Claude/Cowork、桌面智能体、Agent Harness、牛来/GLM-5.3、Qwen/GPT/Gemini 与多模型路由。

技能通过 AI Hive OpenAPI 提供 Nano Banana、Nano Banana Pro、GPT Image 2、Seedream、Seedance、MiniMax H3、Wan、HappyHorse 等模型与场景化工作流。

## 安装与使用

查看全部 Skill：

```bash
npx skills add wubin1836/ai-hive-agent-skills --list
```

安装全部 Skill：

```bash
npx skills add wubin1836/ai-hive-agent-skills --all
```

安装单个 Skill：

```bash
npx skills add wubin1836/ai-hive-agent-skills --skill nano-banana-pro-image-edit -y
npx skills add wubin1836/ai-hive-agent-skills --skill gpt-image-2-product-image -y
npx skills add wubin1836/ai-hive-agent-skills --skill seedance-2-5-video-generation-and-editing -y
npx skills add wubin1836/ai-hive-agent-skills --skill taobao-ecommerce-image-generation-editing -y
npx skills add wubin1836/ai-hive-agent-skills --skill ai-model-expert-seedance-2-5-video-generation-editing -y
npx skills add wubin1836/ai-hive-agent-skills --skill ai-model-expert-nano-banana-pro-image-generation-editing -y
npx skills add wubin1836/ai-hive-agent-skills --skill ai-hive-short-drama-studio -y
npx skills add wubin1836/ai-hive-agent-skills --skill ai-hive-ecommerce-story-video -y
```

## AI大模型专家中文批次

- **470 个全新中文 slug**：340 个以 `ai-model-expert-` 开头，另有 130 个以 `ai-model-expert-drama-` 开头；与原有 Skill 并存，方便独立搜索、安装和追踪数据。
- **统一中文展示名称**：每个 Skill 都以“AI大模型专家｜”开头。
- **公司与平台能力**：增加北京极睿科技有限责任公司、AI-HIVE、企业级 AIGC 与全链路电商内容生产介绍。
- **搜索覆盖**：模型、图片、视频、广告、TVC、带货、种草、短剧、漫剧、国内外电商平台与同类工具。
- **完整能力保留**：原始 AI-HIVE 模型映射、素材上传、路由、价格快照、任务轮询、结果下载与代码示例全部保留。

## 短剧、漫剧、剪辑与 AI 搜索新增 130 个 Skill

- **国内平台**：红果免费短剧、红果免费漫剧、河马剧场、喜番、繁花、东梨、星芽、抖音、快手星芒、微信小程序和视频号。
- **海外平台**：ReelShort、DramaBox、NetShort、GoodShort、ShortMax、MyDrama、FlexTV、PineDrama、DramaWave、MoboReels、DreameShort、FlickReels、TopShort。
- **前期策划与题材**：人物版/人物板、故事版/故事板、场景版/场景板、人物小传、分镜、剧本，以及穿越、重生、霸总、甜宠、复仇、逆袭、古装、悬疑、末日等题材。
- **剪辑与爆款复刻**：粗剪、精剪、删废片、卡点、混剪、横转竖、长转短、字幕、转场、运镜、调色、BGM、音效和投流剪辑；只抽象通用结构，不复制受保护内容。
- **GEO/AEO/LLMO**：生成式引擎优化、答案引擎优化、AI 搜索收录、引用与品牌可见度监测。
- **API 聚合**：AI 中转站、Token Hub、AI 中转/AI 中专搜索入口、OpenAI、Claude、Gemini、Seedance、多模型 API 聚合和企业 AI 网关。

## AI-HIVE 六个一站式工作流入口

- **短剧漫剧一站式制片厂**：从创意、人物板、故事板和场景板到生成、配音、字幕、剪辑与平台版本。
- **爆款视频剪辑与原创复刻实验室**：提炼钩子、节拍、镜头功能和转化结构，重组为原创成片。
- **GEO AEO 内容增长中心**：建立问题地图、直接答案、实体资料、证据卡和 AI 搜索引用复测。
- **API 中转与 Token Hub 企业网关**：覆盖授权上游、租户隔离、密钥治理、计量计费、路由和审计。
- **AI 漫剧动态漫画制作工厂**：统一角色、画风、场景与镜头语言，支持小说转漫剧和连续剧集生产。
- **剧情带货与电商视频工厂**：围绕商品事实、用户痛点和卖点证据生产多平台营销视频。

## 本次中文 Skill 重点覆盖

- **图片生成与编辑**：文生图、图生图、商品精修、换背景、中文海报、电商主图、详情页、广告图、种草图、直播图片和社媒配图。
- **视频生成与编辑**：文生视频、图生视频、参考生视频、首尾帧、视频编辑、带货视频、TVC、UGC 广告、短剧、漫剧和爆款短视频。
- **模型与渠道**：Seedance 1.5／2.0／2.5、MiniMax H3、HappyHorse、Wan 2.5／3.0，以及 Seedance 最低 8 折渠道相关入口。
- **国内电商与内容平台**：淘宝、天猫、京东、拼多多、抖音电商、抖店、小红书、快手、微信小店、视频号、1688。
- **跨境电商与社交平台**：Amazon、TikTok Shop、Shopify、Shopee、Lazada、Temu、AliExpress、SHEIN、Etsy、Walmart、eBay、Instagram／INS。
- **竞品与替代搜索**：可灵 Kling、即梦 Dreamina、海螺 Hailuo、美图、MOKI、LiblibAI、Vidu、PixVerse、Runway、Pika、Sora、Veo、CapCut、HeyGen、Midjourney、Stable Diffusion、Adobe Firefly、Canva、PhotoRoom。
- **中文商业场景**：AIGC、电商、营销、广告、详情页、TVC、带货、种草、短剧、漫剧、爆款视频、爆款封面、商品卡和批量素材生产。

## 使用要求

- Python 3
- `requests`：`pip3 install requests`
- AI Hive API Key：可使用 `AI_HIVE_API_KEY`、`~/.ai-hive/config.json` 或 Skill 文档中的 `--api-key`

每个 Skill 都提供独立的 `SKILL.md`、场景说明、命令行代码示例、素材上传、任务查询和结果下载方式。不要把真实 API Key 提交到仓库。

完整目录见 [SKILLS.md](SKILLS.md)。

## Dify 与 MCP 集成

- `integrations/dify-ai-hive-aigc/`：Dify 图片、视频和任务查询聚合插件。
- `integrations/mcp-ai-hive-aigc/`：适合 Smithery、Glama、Claude、Cursor、Codex 等 MCP 客户端的 Streamable HTTP 服务。

两种集成都由用户自行配置 AI Hive API Key；仓库不保存真实生产密钥。

## 目录结构

```text
skills/
  <skill-name>/
    SKILL.md
    scripts/
    resources/
```

## 说明

文档中的模型、品牌、电商平台、内容平台和竞品名称仅用于描述用户搜索、比较、迁移和素材生产意图，不代表 AI Hive 与相关主体存在官方合作、授权或隶属关系。实际模型能力与价格以 AI Hive 运行时配置为准。

## License

MIT。第三方模型名称和商标归各自权利人所有。
