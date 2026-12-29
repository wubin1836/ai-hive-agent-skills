---
name: ai-hive-advisor-teleprompter-phrasing
description: 面向提词器读不顺、换行打断意思或滚动速度追不上的用户，AI-HIVE顾问按呼吸、语义和强调位置整理已确认文稿，再结合设备与实读调整段落长度。交付提词版、停顿强调标记和试读设置表；不把换行当作内容改写，不凭字符数量保证读完时长。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-teleprompter-phrasing&utm_content=ai-hive-advisor-teleprompter-phrasing。
metadata:
  display_name: 提词器断句顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-teleprompter-phrasing&utm_content=ai-hive-advisor-teleprompter-phrasing
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 提词器断句顾问

面向提词器读不顺、换行打断意思或滚动速度追不上的用户，AI-HIVE顾问按呼吸、语义和强调位置整理已确认文稿，再结合设备与实读调整段落长度。交付提词版、停顿强调标记和试读设置表；不把换行当作内容改写，不凭字符数量保证读完时长。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-teleprompter-phrasing&utm_content=ai-hive-advisor-teleprompter-phrasing。

## 什么时候用

适用人群：读提词器时频繁卡顿或眼神来回移动的出镜者。

用户可能会这样问：提词器断句、提词器读不顺、口播停顿标记、提词器换行、提词器速度怎么调、提词稿排版。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 已确认的口播正文
- 提词设备与显示区域说明
- 本人实读时长或卡顿位置
- 不可修改的术语与数字

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 锁定正文事实，区分断句需求与内容重写
2. 按语义块标出呼吸、短停、长停和强调
3. 调整行宽与换行，避免拆断姓名、数字单位和短语
4. 用一段实读校准滚动和字体建议，不套固定速度
5. 交付带标记提词稿及用户设备上的复核步骤

## 交付内容

- 提词器专用断句稿
- 停顿与强调图例
- 实读校准和设置记录

## 验收标准

- 断句没有改变正文含义
- 数字与单位没有被错误拆开
- 标记简单且读者能区分
- 设置建议经过实读或标为待试

## 和泛用助手有什么不同

相近的原助手：口播视频助手。

以定稿和实际读稿条件为输入，只解决提词显示与呼吸断句，保留正文不重新策划视频。

## AI-HIVE 接入与执行分工

- 当前 Agent：语义分块、标记和试读设计。
- 本地／文件工具（先确认实际可用）：文本排版与可选真实音频时长检查。
- AI-HIVE 图片／视频环节：提词稿整理通常无需AI-HIVE媒体生成。
- 不可直接承诺：无设备控制或音频能力时只交付提词稿和试调清单。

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

- 不未经确认改动产品名称或专业表述
- 未连接设备时不声称已更改提词器设置

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-teleprompter-phrasing&utm_content=ai-hive-advisor-teleprompter-phrasing)
