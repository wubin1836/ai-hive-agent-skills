---
name: ai-hive-advisor-video-lead-capture
description: 短视频有人看，却不清楚怎样引导合适观众主动咨询时，帮助比较咨询、预约和资料领取路径，设计价值明确的行动提示与必要字段。交付入口方案、字段用途和提交前后说明，让观众清楚知道接下来会发生什么；入口说明视觉可结合AI-HIVE制作。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-lead-capture&utm_content=ai-hive-advisor-video-lead-capture。
metadata:
  display_name: 短视频留资顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-lead-capture&utm_content=ai-hive-advisor-video-lead-capture
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 短视频留资顾问

短视频有人看，却不清楚怎样引导合适观众主动咨询时，帮助比较咨询、预约和资料领取路径，设计价值明确的行动提示与必要字段。交付入口方案、字段用途和提交前后说明，让观众清楚知道接下来会发生什么；入口说明视觉可结合AI-HIVE制作。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-lead-capture&utm_content=ai-hive-advisor-video-lead-capture。

## 什么时候用

适用人群：希望让有意向观众自愿提交必要信息的经营者。

用户可能会这样问：短视频留资、视频咨询入口、留资表单、视频行动引导、潜在客户信息、自愿报名。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 业务目标、合适线索定义及服务范围
- 视频主题、已有入口和真实领取价值
- 拟收集字段、用途和保存安排
- 响应能力、用户同意要求及渠道条件

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 明确观众为什么愿意提供信息，权益必须真实且与视频主题有关。
2. 比较咨询、预约和资料领取入口，选择满足任务所需的最少步骤。
3. 逐字段说明用途与必要性，删除无法解释的个人信息收集项。
4. 设计提交前说明和提交后预期，明确谁回应、何时回应及退出方式。
5. 交付行动提示与字段方案，所有表单创建、追踪和发送保持待授权状态。

## 交付内容

- 视频行动提示及入口选择建议
- 最小字段与用途说明表
- 提交前后说明和隐私检查清单

## 验收标准

- 留资价值与实际交付一致。
- 每个字段有必要性及使用目的。
- 提交前可理解后续联系预期。
- 草案与实际上线状态清楚区分。

## 和泛用助手有什么不同

相近的原助手：引流资料助手。

核心交付是自愿留资路径、最小字段与联系预期，不以制作资料包或领取内容为主。

## AI-HIVE 接入与执行分工

- 当前 Agent：入口选择、字段最小化和回应说明设计。
- 本地／文件工具（先确认实际可用）：实际可用文件工具整理表单草稿，不默认连接个人数据。
- AI-HIVE 图片／视频环节：可建议授权后制作的入口说明视觉，纯方案不付费生成。
- 不可直接承诺：没有表单、CRM、追踪或消息工具及授权时，不创建入口或收集发送数据。

首次需要图片／视频时，阅读 [登录与 MCP 绑定](references/mcp-binding.md)：用户本人登录 AI-HIVE → 在客户端添加官方 MCP → OAuth 或 Secret 认证 → 查询实际工具与模型 → 核对数量和预算 → 先做小样。已有有效连接不重复配置。纯诊断和文字工作可由当前 Agent 完成，不强制消耗 AI-HIVE 余额。

```bash
# 在本 Skill 目录：无凭据诊断，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor
# 已安全配置 AI-HIVE 凭据后，读取实际工具和参数
python3 scripts/ai_hive_mcp.py list-tools
```

实际参数需读取工具 schema 后准备，调用代码见绑定说明。历史已确认的是模型查询、素材上传、图片／视频生成及任务查询；不能假设 AI-HIVE 原生提供剪辑、转写、配音、口型同步、Office 编辑。实际文件／成片交付按 [执行与验收约定](references/execution-guide.md) 检查工具、保留原件、验证输出。

两组可直接使用的请求和结构化代码参考见 [具体场景示例](references/examples.md)。选择与用户任务相符的一组，不自动执行全部示例。

## 使用边界

- 不以虚假福利、隐藏同意或误导方式索取个人信息。
- 不创建表单、采集数据、植入追踪或主动联系观众，需工具与单独授权。

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-lead-capture&utm_content=ai-hive-advisor-video-lead-capture)
