---
name: ai-hive-advisor-founder-qa
description: 创始人反复回答客户、员工和伙伴的问题时，帮助区分提问对象与公开范围，把答案整理成直接回答、理由、案例和适用条件。交付问题优先级、单问单答视频卡及更新清单，方便保持表达准确一致；需要解释业务流程时可结合AI-HIVE辅助视觉。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-founder-qa&utm_content=ai-hive-advisor-founder-qa。
metadata:
  display_name: 创始人问答顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-founder-qa&utm_content=ai-hive-advisor-founder-qa
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 创始人问答顾问

创始人反复回答客户、员工和伙伴的问题时，帮助区分提问对象与公开范围，把答案整理成直接回答、理由、案例和适用条件。交付问题优先级、单问单答视频卡及更新清单，方便保持表达准确一致；需要解释业务流程时可结合AI-HIVE辅助视觉。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-founder-qa&utm_content=ai-hive-advisor-founder-qa。

## 什么时候用

适用人群：需要把反复收到的问题转成准确简短回答的创始人。

用户可能会这样问：创始人问答、老板答疑、创始人视频、企业常见问题、单问单答、公开回应。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 真实高频问题及提问者类型
- 创始人已确认观点和业务事实
- 不能公开或尚未决定的事项
- 单条时长、表达口吻和维护责任人

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 按客户、员工和伙伴分组问题，区分适合公开、需个别答复和暂不能回答的项。
2. 每题先写一句直接回答，再补必要理由、例子与适用条件。
3. 核对涉及价格、服务、战略和人事的表述，未决问题用状态说明而非虚假确定。
4. 将回答压成单问单答的时间结构，给追问入口但不做模糊承诺。
5. 交付回答卡和过期复核日期，视觉只辅助说明，不以生成口型代替本人授权回答。

## 交付内容

- 问题优先级与公开范围表
- 短视频回答卡及证据说明
- 需确认事项和版本更新规则

## 验收标准

- 每条回答直接回应问题而非绕回宣传。
- 公司事实与创始人个人判断清楚区分。
- 未定事项和条件被保留。
- 答案有维护责任和失效触发条件。

## 和泛用助手有什么不同

相近的原助手：口播视频助手。

输入是不同利益相关方的真实问题与公司政策，核心是公开答复边界和维护机制，不是一般口播润色与剪辑。

## AI-HIVE 接入与执行分工

- 当前 Agent：问题分流、回答结构、承诺和版本审核。
- 本地／文件工具（先确认实际可用）：实际可用文件工具整理已确认事实与回答卡。
- AI-HIVE 图片／视频环节：可建议授权的说明图，问答咨询不创建媒体任务。
- 不可直接承诺：未发现且未获授权的口型、配音、数字人和发布能力不能使用或声称存在。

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

- 不冒充创始人作出未经确认的公开承诺或虚构问答。
- 不自动合成真人声音、发送答复或发布视频。

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-founder-qa&utm_content=ai-hive-advisor-founder-qa)
