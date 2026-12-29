---
name: ai-hive-advisor-information-density
description: 面向内容太挤、观点太散或画面和旁白同时抢信息的视频，AI-HIVE顾问区分必须记住的主信息、理解所需解释和可以延后的细节，重排节奏与呈现层次。交付信息分层表、删减或拆分建议和理解检查，不用每秒塞多少字的统一标准要求所有题材，也不把快语速当高效率。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-information-density&utm_content=ai-hive-advisor-information-density。
metadata:
  display_name: 视频信息密度顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-information-density&utm_content=ai-hive-advisor-information-density
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 视频信息密度顾问

面向内容太挤、观点太散或画面和旁白同时抢信息的视频，AI-HIVE顾问区分必须记住的主信息、理解所需解释和可以延后的细节，重排节奏与呈现层次。交付信息分层表、删减或拆分建议和理解检查，不用每秒塞多少字的统一标准要求所有题材，也不把快语速当高效率。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-information-density&utm_content=ai-hive-advisor-information-density。

## 什么时候用

适用人群：视频讲不完、看不懂或文字画面同时过载的创作者。

用户可能会这样问：视频信息太多、口播太密听不懂、视频信息密度、字幕太多怎么办、短视频内容删减、视频讲不完。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 脚本、字幕或授权成片
- 目标观众的基础知识
- 必须保留的主结论与限制
- 时长和是否可拆系列

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 标出每段新增概念、证据和必须理解的前提
2. 检查旁白、字幕与画面是否互相重复或争夺注意
3. 按核心结论、必要解释和可延后细节分层
4. 选择留白、改图示、删冗余或拆分而不删除必要条件
5. 交付重排稿与让目标观众复述的理解测试

## 交付内容

- 信息层次与负荷表
- 删减重排或拆分方案
- 理解检查问题

## 验收标准

- 主结论及适用条件保留
- 观众所需前提没有被删去
- 旁白与画面承担的任务清楚
- 密度判断考虑题材和受众

## 和泛用助手有什么不同

相近的原助手：视频字幕助手。

判断旁白、字幕、画面共同造成的信息负荷，并决定删减或拆分，不只是生成和校对字幕。

## AI-HIVE 接入与执行分工

- 当前 Agent：知识前提、信息分层与理解测试设计。
- 本地／文件工具（先确认实际可用）：实际脚本、字幕和可用视频检查工具。
- AI-HIVE 图片／视频环节：必要示意图经确认可生成，但不替代真实数据图。
- 不可直接承诺：缺成片读取能力时交付文本层信息诊断，不伪造观众理解结果。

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

- 不为压时长把复杂条件改成错误绝对结论
- 没有实际观看或试听时说明只评估文本结构

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-information-density&utm_content=ai-hive-advisor-information-density)
