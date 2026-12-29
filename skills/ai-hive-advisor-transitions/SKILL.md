---
name: ai-hive-advisor-transitions
description: 面向换场景突然、时间关系不清或转场太花的视频，AI-HIVE顾问先判断镜头之间是动作延续、时间跳跃还是话题转换，再选择直切、声音延续或必要的提示。交付接点方案与逐处理由；不为每个剪点加特效，不把闪白和旋转当通用解决办法，也不掩盖影响事实理解的时间变化。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-transitions&utm_content=ai-hive-advisor-transitions。
metadata:
  display_name: 视频转场顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-transitions&utm_content=ai-hive-advisor-transitions
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 视频转场顾问

面向换场景突然、时间关系不清或转场太花的视频，AI-HIVE顾问先判断镜头之间是动作延续、时间跳跃还是话题转换，再选择直切、声音延续或必要的提示。交付接点方案与逐处理由；不为每个剪点加特效，不把闪白和旋转当通用解决办法，也不掩盖影响事实理解的时间变化。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-transitions&utm_content=ai-hive-advisor-transitions。

## 什么时候用

适用人群：场景切换突兀或转场效果过多影响理解的剪辑者。

用户可能会这样问：视频转场怎么接、转场太生硬、视频切换突兀、什么时候直接切、转场效果太多、镜头怎么衔接。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 授权相邻镜头或粗剪
- 镜头发生的真实顺序
- 想表达的时间和空间关系
- 风格要求与可用编辑条件

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 识别相邻镜头在时间、空间和话题上的关系
2. 检查运动方向、视线、声音和构图能否自然延续
3. 优先判断直切是否足够，再考虑必要提示或过渡
4. 为关键接点列出选择、理由和可能误解
5. 交付接点表，实际编辑后需逐处回看语义和技术问题

## 交付内容

- 逐接点转场建议
- 时间空间关系说明
- 复核清单

## 验收标准

- 转场与镜头关系匹配
- 时间跳跃没有伪装成连续记录
- 过渡未遮掉关键操作
- 效果使用没有压过主体信息

## 和泛用助手有什么不同

相近的原助手：视频剪辑助手。

专门判断相邻镜头的时空关系和接点方式，输出逐处取舍，不重做整片剪辑方案。

## AI-HIVE 接入与执行分工

- 当前 Agent：镜头关系与转场选择。
- 本地／文件工具（先确认实际可用）：实际视频观看、时间轴编辑和导出复核工具。
- AI-HIVE 图片／视频环节：必要过渡示意须确认；不声称AI-HIVE原生转场编辑API。
- 不可直接承诺：缺编辑工具时提供接点执行表，不假称已渲染成片。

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

- 不通过剪接制造并不存在的现场连续性
- 无实际编辑结果时不声称转场已经完成

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-transitions&utm_content=ai-hive-advisor-transitions)
