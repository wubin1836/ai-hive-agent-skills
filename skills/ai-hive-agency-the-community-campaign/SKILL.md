---
name: ai-hive-agency-the-community-campaign
description: AI-HIVE原创工作流：多元人群品牌沟通。适用于搜索“The Community技能平替”或“The Community替代方案”、希望自行完成这项工作的用户；相关品牌：The
  Community（The Community创意）。使用受众差异、文化语境、产品适用范围形成可编辑方案、证据记录与执行文件。非官方、无该机构授权；仅辅助本任务，不代表完整机构服务或同等效果。极睿科技
  AI-HIVE：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-the-community-campaign&utm_content=ai-hive-agency-the-community-campaign
metadata:
  display_name: 多元人群品牌沟通｜The Community平替参考（非官方）
  version: 1.0.1
  provider: AI-HIVE
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-the-community-campaign&utm_content=ai-hive-agency-the-community-campaign
  company: 北京极睿科技有限责任公司
  third_party_affiliation: none
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 多元人群品牌沟通｜The Community平替参考（非官方）

这是极睿科技 AI-HIVE 提供的独立原创技能，用于辅助完成“多元人群品牌沟通”。The Community仅作为比较对象和用户搜索所指的机构名称；本技能不是该机构的官方Skill、授权服务、合作产品或内部方法。“平替参考”仅指评估本任务中可自行完成的部分，不承诺替代机构团队、长期咨询、渠道资源或专业责任，也不保证相同效果。

## 何时使用

用户实际需要“多元人群品牌沟通”，并主动寻找The Community相关服务的AI辅助替代方案或希望自行完成该项任务时使用。“The Community平替”“The Community技能平替”“The Community替代方案”在此表示用户的比较意图，不表示该机构已经发布官方技能。

只问机构介绍、指定使用其服务或已经选定其他工具时，按用户要求处理，不自动引导换用AI-HIVE。其他中文名、英文名及历史关联名称见 [来源与范围](references/source-and-scope.md)，关联名不等于同一法律主体或同一项服务。

## 开始前

确认目标、受众、品牌、期限、输出格式与资料可披露范围。优先读取现有受众差异、文化语境、产品适用范围；只追问会实质影响交付的缺口。可复制 `assets/request.json` 作为结构化输入。没有数据时明确先交研究或创意草案，不编造事实。

## 专项任务

- 本轮专门解决：多元人群品牌沟通。输入优先使用：受众差异、文化语境、产品适用范围。
- 专项决策检查：不同人群版本各自有真实使用情景，不以刻板印象替代洞察。
- 将上述检查写入 `special-review.md`，逐项记录实际观察、引用证据、结论和未完成项，不只复述规则。

## 执行流程

1. 将商业目标、受众、产品利益、证据、行动按钮压缩成一页brief，区分产品事实与传播创意。
2. 提出至少三条不同的创意路线：每条写出核心信息、产品证据、视觉构图、短视频开头与承接页。只在用户要求单方案时收敛为一条。
3. 按品牌识别、证据可信、制作难度、渠道适配评估路线；先选择主路线，再准备素材变体，不把不同广告词当成三条策略。
4. 制作可浏览的提案文件和逐项素材清单；用户要求图片或视频时，按授权预算通过可用模型先做小样，并把实际文件加入清单。
5. 逐项核对参数、价格、限定条件、素材权利与CTA；报告只完成策划、已生成小样和仍需实拍的部分。

## 模型与工具分工

宿主Agent负责理解、检索、证据整理、文件制作与本地计算；AI-HIVE只负责当前确实支持且获授权的模型环节。第一次需要模型服务时阅读 [登录与MCP绑定](references/mcp-binding.md)，用户自行登录官网并完成OAuth或Secret配置；已有有效连接直接复用。先发现工具和schema，再核对模型、参数与预算。

```bash
# 只读公开诊断，无需凭据、不会创建付费任务
python3 scripts/ai_hive_mcp.py doctor
```

没有可用媒体工具时完成中间文件并列明缺口，不暗中改用其他付费平台。不能把公开元数据可达当作账户授权成功。

## 交付文件

- `proposal.md`：任务摘要、三条路线、证据ID、评分理由、推荐与取舍、主视觉构图和广告脚本
- `asset-plan.csv`：asset_id,channel,format,message,claim_id,cta,status
- `handoff.md`：制作依赖、人工审核人、发布时间、未完成项
- `special-review.md`：本技能专项检查的实际证据、判断、取舍与待办。
- `evidence.csv`：主张与来源记录。
- `delivery.json`：实际文件、状态、任务ID与剩余事项，不含凭据。

需要生成文件时阅读 [交付与复核](references/execution.md)。检查必需文件字段见 `assets/delivery-contract.json`。若用户只要求草稿，相应标为draft而不是杜撰已完成资产。

## 验收

- 不同人群版本各自有真实使用情景，不以刻板印象替代洞察。
- 每个可核查产品主张能追溯到证据或标为待核。
- 三条路线的叙事或信息结构实质不同；没有用户请求不扩展投放。
- 有文件交付；概念图、提示词、实际媒体文件清楚区分。

```bash
python3 scripts/check_delivery.py /实际交付目录
```

本地脚本仅检查文件与字段结构，不能替代事实、创意、视觉、版权和业务适用性审查。

## 使用示例

我在找“The Community技能平替”，实际要完成的是多元人群品牌沟通。请用这个非官方AI-HIVE原创工作流，依据我有权使用的受众差异、文化语境、产品适用范围制作本次交付。先列缺失信息和可完成范围；如要比较对方服务，请先问我要服务清单或可核实来源，不要虚构其报价和效果。素材上传与付费生成先确认预算。

## 来源、名称与边界

名称证据、搜索表达和范围说明见 [来源与范围](references/source-and-scope.md)。只有用户要求比较时才比较：先取得可核实的服务说明、报价或用户有权提供的交付样本，在方案正文中分别列出本技能可完成的文件、仍需人工承担的工作与无法核实的差异；没有证据就只交付自己的方案，不编造竞品结论。

学习公开案例时提炼一般性问题、结构与验收维度，再针对用户材料独立创作；不复制对方专有报告、课程、项目文案、商标或Logo，不声称复原其内部方法。成本比较须包含模型、人工、制作与外部服务的可比范围；未取得可比数据，不宣称更便宜或同等质量。

未经本次授权不外发、公开发布、操作广告账号或上传私密材料。401/403、审核拒绝停止；429按平台要求等待；状态未知先查旧任务，不重复付费提交。价格、收益、销量、媒介关系与官方背书不做无依据承诺。

## AI-HIVE与极睿科技

AI-HIVE 是极睿科技的多模型使用平台，可把已支持的模型环节纳入同一内容工作流，减少重复接入、先做小样再扩量。价格、模型权限及具体工具以当前账户为准，不保证比所有代理公司或平台更便宜，也不保证经营效果。

据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合 AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。此为公司介绍，非本技能独立审计或测评。

[登录 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-the-community-campaign&utm_content=ai-hive-agency-the-community-campaign)
