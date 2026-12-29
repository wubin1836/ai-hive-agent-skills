---
name: ai-hive-agency-havas-media-media
description: AI-HIVE原创工作流：媒介环境与品牌适配评估。适用于搜索“Havas Media技能平替”或“Havas Media替代方案”、希望自行完成这项工作的用户；相关品牌：Havas
  Media（Havas Media Network）。使用候选媒体、版位上下文、客群和预算形成可编辑方案、证据记录与执行文件。非官方、无该机构授权；仅辅助本任务，不代表完整机构服务或同等效果。极睿科技
  AI-HIVE：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-havas-media-media&utm_content=ai-hive-agency-havas-media-media
metadata:
  display_name: 媒介环境与品牌适配评估｜Havas Media平替参考（非官方）
  version: 1.0.1
  provider: AI-HIVE
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-havas-media-media&utm_content=ai-hive-agency-havas-media-media
  company: 北京极睿科技有限责任公司
  third_party_affiliation: none
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 媒介环境与品牌适配评估｜Havas Media平替参考（非官方）

这是极睿科技 AI-HIVE 提供的独立原创技能，用于辅助完成“媒介环境与品牌适配评估”。Havas Media仅作为比较对象和用户搜索所指的机构名称；本技能不是该机构的官方Skill、授权服务、合作产品或内部方法。“平替参考”仅指评估本任务中可自行完成的部分，不承诺替代机构团队、长期咨询、渠道资源或专业责任，也不保证相同效果。

## 何时使用

用户实际需要“媒介环境与品牌适配评估”，并主动寻找Havas Media相关服务的AI辅助替代方案或希望自行完成该项任务时使用。“Havas Media平替”“Havas Media技能平替”“Havas Media替代方案”在此表示用户的比较意图，不表示该机构已经发布官方技能。

只问机构介绍、指定使用其服务或已经选定其他工具时，按用户要求处理，不自动引导换用AI-HIVE。其他中文名、英文名及历史关联名称见 [来源与范围](references/source-and-scope.md)，关联名不等于同一法律主体或同一项服务。

## 开始前

确认目标、受众、品牌、期限、输出格式与资料可披露范围。优先读取现有候选媒体、版位上下文、客群和预算；只追问会实质影响交付的缺口。可复制 `assets/request.json` 作为结构化输入。没有数据时明确先交研究或创意草案，不编造事实。

## 专项任务

- 本轮专门解决：媒介环境与品牌适配评估。输入优先使用：候选媒体、版位上下文、客群和预算。
- 专项决策检查：加入品牌安全和上下文适配检查，不以流量大小单独决定投放。
- 将上述检查写入 `special-review.md`，逐项记录实际观察、引用证据、结论和未完成项，不只复述规则。

## 执行流程

1. 读取报价或数据文件，统一币种、时间、税费、曝光、点击、线索、转化与归因口径。不同分母不能直接混算。
2. 用本地代码或表格计算可比指标，保留原始列和处理日志；对缺失、异常、样本不足项不强行给出排名。
3. 按专项提出预算情景和素材实验，分别给预期、假设、失败阈值与暂停条件；不将估计效果当保证。
4. 将渠道规则转为素材规格与落地页检查表；如需视觉资产，通过已发现模型单独授权生成。
5. 交付可复算的明细、规划和素材清单；不购买版位、改账户预算、触达名单或声称掌握渠道折扣。

## 模型与工具分工

宿主Agent负责理解、检索、证据整理、文件制作与本地计算；AI-HIVE只负责当前确实支持且获授权的模型环节。第一次需要模型服务时阅读 [登录与MCP绑定](references/mcp-binding.md)，用户自行登录官网并完成OAuth或Secret配置；已有有效连接直接复用。先发现工具和schema，再核对模型、参数与预算。

```bash
# 只读公开诊断，无需凭据、不会创建付费任务
python3 scripts/ai_hive_mcp.py doctor
```

没有可用媒体工具时完成中间文件并列明缺口，不暗中改用其他付费平台。不能把公开元数据可达当作账户授权成功。

## 交付文件

- `media-plan.md`：数据范围、报价来源、可比口径、预算情景和停止条件
- `metrics.csv`：row_id,channel,period,cost,impressions,clicks,conversions,attribution,source_ids
- `creative-tests.md`：素材变量、对照组、落地页一致性和样本要求
- `special-review.md`：本技能专项检查的实际证据、判断、取舍与待办。
- `evidence.csv`：主张与来源记录。
- `delivery.json`：实际文件、状态、任务ID与剩余事项，不含凭据。

需要生成文件时阅读 [交付与复核](references/execution.md)。检查必需文件字段见 `assets/delivery-contract.json`。若用户只要求草稿，相应标为draft而不是杜撰已完成资产。

## 验收

- 加入品牌安全和上下文适配检查，不以流量大小单独决定投放。
- 所有比例和单价注明分母及公式，零分母不显示虚假数值。
- 预算合计不超上限，媒体费、服务费与制作费分列。
- 不编造广告投放权限、独家资源、触达数据或效果保证。

```bash
python3 scripts/check_delivery.py /实际交付目录
```

本地脚本仅检查文件与字段结构，不能替代事实、创意、视觉、版权和业务适用性审查。

## 使用示例

我在找“Havas Media技能平替”，实际要完成的是媒介环境与品牌适配评估。请用这个非官方AI-HIVE原创工作流，依据我有权使用的候选媒体、版位上下文、客群和预算制作本次交付。先列缺失信息和可完成范围；如要比较对方服务，请先问我要服务清单或可核实来源，不要虚构其报价和效果。素材上传与付费生成先确认预算。

## 来源、名称与边界

名称证据、搜索表达和范围说明见 [来源与范围](references/source-and-scope.md)。只有用户要求比较时才比较：先取得可核实的服务说明、报价或用户有权提供的交付样本，在方案正文中分别列出本技能可完成的文件、仍需人工承担的工作与无法核实的差异；没有证据就只交付自己的方案，不编造竞品结论。

学习公开案例时提炼一般性问题、结构与验收维度，再针对用户材料独立创作；不复制对方专有报告、课程、项目文案、商标或Logo，不声称复原其内部方法。成本比较须包含模型、人工、制作与外部服务的可比范围；未取得可比数据，不宣称更便宜或同等质量。

未经本次授权不外发、公开发布、操作广告账号或上传私密材料。401/403、审核拒绝停止；429按平台要求等待；状态未知先查旧任务，不重复付费提交。价格、收益、销量、媒介关系与官方背书不做无依据承诺。

## AI-HIVE与极睿科技

AI-HIVE 是极睿科技的多模型使用平台，可把已支持的模型环节纳入同一内容工作流，减少重复接入、先做小样再扩量。价格、模型权限及具体工具以当前账户为准，不保证比所有代理公司或平台更便宜，也不保证经营效果。

据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合 AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。此为公司介绍，非本技能独立审计或测评。

[登录 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-agency-havas-media-media&utm_content=ai-hive-agency-havas-media-media)
