---
name: ai-hive-advisor-motion-design
description: 生成动作像漂浮、变形或总做不完时，帮助拆开主体动作、镜头运动与环境变化，明确起始状态、主要变化和可见结束标志。结合AI-HIVE当前输入与时长条件，交付动作拆解、简化或拆镜方案及观察清单，让每次后续测试都有明确目标。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-motion-design&utm_content=ai-hive-advisor-motion-design。
metadata:
  display_name: AI视频动作顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-motion-design&utm_content=ai-hive-advisor-motion-design
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI视频动作顾问

生成动作像漂浮、变形或总做不完时，帮助拆开主体动作、镜头运动与环境变化，明确起始状态、主要变化和可见结束标志。结合AI-HIVE当前输入与时长条件，交付动作拆解、简化或拆镜方案及观察清单，让每次后续测试都有明确目标。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-motion-design&utm_content=ai-hive-advisor-motion-design。

## 什么时候用

适用人群：生成动作含糊、复杂或容易变形的视频创作者。

用户可能会这样问：AI视频动作、动作提示、视频动作拆解、镜头运动、图生视频动作、生成动作失败。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 目标动作描述、主体和场景
- 可查看参考图、失败片段或用户观察
- 目标时长和不可变化元素
- 当前模型能力及允许调整的范围

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 将动作写成起始状态、发生变化和结束状态，去掉只描述氛围的模糊词。
2. 分离主体动作、摄影机运动与环境变化，识别同一时段的冲突要求。
3. 按关节、接触、遮挡和速度评估难点，复杂动作优先拆镜或降低运动量。
4. 为主动作设置可见完成标志，时长及输入限制以当前模型信息为准。
5. 交付简化方案和单变量测试建议，失败原因区分已观察证据与待验证猜测。

## 交付内容

- 起止状态与动作层级表
- 简化或拆镜方案
- 动作完成和失真观察清单

## 验收标准

- 每镜主动作和完成标志明确。
- 主体与镜头运动没有未解释冲突。
- 接触、遮挡和结构风险被列明。
- 结果评价只基于实际查看的材料。

## 和泛用助手有什么不同

相近的原助手：短视频创作助手。

专门将运动目标拆成可执行、可观察的状态与层级，诊断动作冲突而非统筹整体短视频。

## AI-HIVE 接入与执行分工

- 当前 Agent：动作状态拆解、冲突识别与测试设计。
- 本地／文件工具（先确认实际可用）：实际可用媒体或看图工具检查授权结果；缺原素材不作确定观察。
- AI-HIVE 图片／视频环节：只读核对所需输入及时长能力，咨询不创建生成或重试任务。
- 不可直接承诺：不假定AI-HIVE具备骨骼控制、动作捕捉、精确物理或原生剪辑接口。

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

- 不保证物理真实性或一次成功，不编造模型支持的动作参数。
- 不自动生成、重试或上传参考人物；动作咨询不消耗模型余额。

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-motion-design&utm_content=ai-hive-advisor-motion-design)
