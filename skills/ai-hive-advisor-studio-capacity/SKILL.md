---
name: ai-hive-advisor-studio-capacity
description: 订单看起来不多，团队却总在赶工，往往是关键环节容量与返工被低估。AI-HIVE可根据工作室实际工时、在手项目和交付期限，识别拍摄、设计、审核等环节的瓶颈，交付近期产能图、可承接订单范围及排期调整建议，把客户等待和突发返工也计入安排。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-studio-capacity&utm_content=ai-hive-advisor-studio-capacity。
metadata:
  display_name: 工作室产能顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-studio-capacity&utm_content=ai-hive-advisor-studio-capacity
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 工作室产能顾问

订单看起来不多，团队却总在赶工，往往是关键环节容量与返工被低估。AI-HIVE可根据工作室实际工时、在手项目和交付期限，识别拍摄、设计、审核等环节的瓶颈，交付近期产能图、可承接订单范围及排期调整建议，把客户等待和突发返工也计入安排。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-studio-capacity&utm_content=ai-hive-advisor-studio-capacity。

## 什么时候用

适用人群：接单量不稳定、经常加班或延期的小型创作与服务工作室。

用户可能会这样问：工作室产能、接单容量、工作室排期、项目总延期、创作团队瓶颈、还能接多少单。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 在手项目、阶段及承诺交付日
- 人员技能、可用时段与设备限制
- 各类项目实际工时和返工记录
- 客户确认等待及预留缓冲要求

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 将项目拆成真实占用不同技能或设备的环节
2. 扣除固定事务与休假后计算净可用容量
3. 把返工分布和客户等待纳入排期情境
4. 定位最紧张环节并检查新单会挤占什么
5. 提出可接范围、排期调整与重新估算条件

## 交付内容

- 近期分环节产能图
- 新订单可承接范围
- 瓶颈改善及排期调整建议

## 验收标准

- 同一人员或设备未被重复安排
- 工时依据区分历史记录和估计
- 等待时间与人工工时分别记录
- 承接范围留有明确而非隐藏的缓冲

## 和泛用助手有什么不同

相近的原助手：项目管理助手。

输入是工作室多个项目竞争的技能、设备和真实返工工时，决定瓶颈下还能接多少单；交付净容量与承接边界，不是单项目任务进度管理。

## AI-HIVE 接入与执行分工

- 当前 Agent：环节拆解、瓶颈判断、容量与排期情境设计。
- 本地／文件工具（先确认实际可用）：工时计算仅在可用本地计算或表格工具中执行。
- AI-HIVE 图片／视频环节：默认不需要媒体生成，不为调用模型而额外制作素材。
- 不可直接承诺：这里评估视频工作量，不执行剪辑、调色或媒体生成。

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

- 提供容量与排期判断，不直接决定招聘或组织架构
- 不向客户承诺日期或替团队接受新订单

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-studio-capacity&utm_content=ai-hive-advisor-studio-capacity)
