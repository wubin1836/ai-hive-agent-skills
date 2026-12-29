---
name: ai-hive-advisor-project-effort-estimation
description: 报价时只算制作时间，漏掉沟通、资料整理和修改，容易做完才发现严重超时。AI-HIVE可把具体项目拆成可估算工作，结合历史记录与不确定因素给出工时范围，分别说明人工投入和日历等待，交付估算明细、假设清单及变更重估条件，便于用户安排接单与交付。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-project-effort-estimation&utm_content=ai-hive-advisor-project-effort-estimation。
metadata:
  display_name: 项目工时估算顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-project-effort-estimation&utm_content=ai-hive-advisor-project-effort-estimation
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 项目工时估算顾问

报价时只算制作时间，漏掉沟通、资料整理和修改，容易做完才发现严重超时。AI-HIVE可把具体项目拆成可估算工作，结合历史记录与不确定因素给出工时范围，分别说明人工投入和日历等待，交付估算明细、假设清单及变更重估条件，便于用户安排接单与交付。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-project-effort-estimation&utm_content=ai-hive-advisor-project-effort-estimation。

## 什么时候用

适用人群：需要为具体服务项目估算投入与合理交期的接单者。

用户可能会这样问：项目工时估算、接单要做多久、报价工时怎么算、修改时间预估、项目交期估算、工时范围。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 项目交付物、数量和验收要求
- 历史类似任务实际工时
- 素材完整度、复杂度与依赖
- 修改轮次、确认时限和可工作时段

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 拆出准备、制作、沟通、修改及交付工作包
2. 用历史记录校准可类比任务的估计
3. 对未知复杂度给出有依据的低中高情景
4. 将人工工时、外部等待和缓冲分别汇总
5. 标出会改变估算的范围变化和重新估算节点

## 交付内容

- 分工作包工时范围
- 工时与日历交期说明
- 估算假设及重估触发条件

## 验收标准

- 汇总工时与明细一致
- 没有把多人同时工作简单等同日历天数
- 资料不齐和修改次数有明确假设
- 没有把缓冲重复计入每项和总项

## 和泛用助手有什么不同

相近的原助手：服务报价助手。

输入聚焦交付数量、工作包、历史工时和等待条件，决定投入范围及何时重估；交付工时和日历时间的拆分，不直接给服务售价或商业报价。

## AI-HIVE 接入与执行分工

- 当前 Agent：工作包拆解、情景估算和不确定性说明。
- 本地／文件工具（先确认实际可用）：工时汇总仅在真实可用计算工具中校验，素材读取需具备对应能力。
- AI-HIVE 图片／视频环节：默认不需要媒体生成，不为调用模型而额外制作素材。
- 不可直接承诺：估算视频制作工时不等于执行剪辑，也不假称分析过未提供素材。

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

- 提供基于假设的估算而非固定工期保证
- 不代替用户报价、承诺交期或更改现有排期

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-project-effort-estimation&utm_content=ai-hive-advisor-project-effort-estimation)
