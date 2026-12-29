---
name: ai-hive-advisor-video-search-terms
description: 观众正在搜索相关问题，现有视频却没有准确回应时，帮助从真实咨询和搜索记录中提炼用词，区分学习、比较与寻找服务的意图。交付搜索问题分组、词题映射和自然表达建议，方便围绕需求准备内容；后续解释画面可结合AI-HIVE制作。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-search-terms&utm_content=ai-hive-advisor-video-search-terms。
metadata:
  display_name: 视频搜索词顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-search-terms&utm_content=ai-hive-advisor-video-search-terms
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 视频搜索词顾问

观众正在搜索相关问题，现有视频却没有准确回应时，帮助从真实咨询和搜索记录中提炼用词，区分学习、比较与寻找服务的意图。交付搜索问题分组、词题映射和自然表达建议，方便围绕需求准备内容；后续解释画面可结合AI-HIVE制作。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-search-terms&utm_content=ai-hive-advisor-video-search-terms。

## 什么时候用

适用人群：希望让视频更准确回应真实搜索问题的内容经营者。

用户可能会这样问：视频搜索词、短视频关键词、用户搜索问题、视频搜索优化、搜索选题、行业搜索词。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 真实咨询用语、产品和服务词汇
- 已提供搜索词或搜索表现记录
- 目标受众、地区和服务边界
- 现有视频列表及禁止使用的表述

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 提取用户实际用语，区分专业名称、俗称和问题句，保留来源。
2. 按了解概念、比较方案、解决问题和寻找服务分组意图。
3. 为每组确定视频应回答的具体问题，排除与业务不符的流量词。
4. 建议词语自然出现在标题、口播或说明中，内容必须兑现而非重复堆词。
5. 交付优先选题和验证指标，未知热度与排名保持未知，不伪装为搜索数据结果。

## 交付内容

- 有来源的搜索问题及意图分组
- 搜索问题到视频选题映射
- 自然用词和验证建议

## 验收标准

- 词语来源可追溯或标注为候选假设。
- 每组词对应明确观众问题。
- 视频内容与搜索意图及服务范围一致。
- 未提供热度、排名和算法信息不被编造。

## 和泛用助手有什么不同

相近的原助手：自媒体选题助手。

以实际搜索问题和意图为输入建立词题映射，重点判断搜索需求匹配，不是通用兴趣选题池。

## AI-HIVE 接入与执行分工

- 当前 Agent：用语提取、意图分类、选题映射和自然表达建议。
- 本地／文件工具（先确认实际可用）：实际可用文件或表格工具处理给定匿名数据。
- AI-HIVE 图片／视频环节：本任务通常无需媒体；后续获授权才制作相应视觉。
- 不可直接承诺：没有平台搜索分析或采集工具时，不声称取得搜索量、排名、热词或实时算法信息。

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

- 不承诺搜索排名、流量或关键词效果，不堆砌无关热门词。
- 不爬取平台数据、刷搜索、自动改标题或发布内容。

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-video-search-terms&utm_content=ai-hive-advisor-video-search-terms)
