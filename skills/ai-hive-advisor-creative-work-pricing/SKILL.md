---
name: ai-hive-advisor-creative-work-pricing
description: 同一幅插画或一组照片，用于个人收藏和商业宣传的条件不同，不能只按制作时间给一个价。AI-HIVE可依据作品成本、使用范围、修改要求和用户提供的参考交易，整理价格情景与假设，交付定价比较、授权条件待确认清单及报价说明，帮助创作者说明价格差异来自哪里。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-creative-work-pricing&utm_content=ai-hive-advisor-creative-work-pricing。
metadata:
  display_name: 个人作品定价顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-creative-work-pricing&utm_content=ai-hive-advisor-creative-work-pricing
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 个人作品定价顾问

同一幅插画或一组照片，用于个人收藏和商业宣传的条件不同，不能只按制作时间给一个价。AI-HIVE可依据作品成本、使用范围、修改要求和用户提供的参考交易，整理价格情景与假设，交付定价比较、授权条件待确认清单及报价说明，帮助创作者说明价格差异来自哪里。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-creative-work-pricing&utm_content=ai-hive-advisor-creative-work-pricing。

## 什么时候用

适用人群：为本人原创摄影、插画、模板等具体作品商定价格的创作者。

用户可能会这样问：个人作品定价、原创插画报价、摄影作品怎么卖、作品商用价格、作品授权范围、原创模板定价。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 具体原创作品及本人权利说明
- 制作成本、交付形式和修改需求
- 拟使用媒介、期限、地域及排他要求
- 用户提供的可比交易与最低可接受条件

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 先确认讨论的是成品、定制还是使用许可
2. 拆清制作、交付和使用范围相关的计价因素
3. 筛选真正可比的参考交易并注明差异
4. 形成范围明确的几个价格情景而非伪精确市场价
5. 写出价格说明及需要专业核实的权利问题

## 交付内容

- 作品价格情景与依据
- 使用范围待确认清单
- 报价解释与条件草案

## 验收标准

- 价格比较使用相近作品和授权范围
- 买断、排他与普通使用许可不被混用
- 没有凭空编造行情或成交记录
- 成本底线与希望售价分别说明

## 和泛用助手有什么不同

相近的原助手：产品定价助手。

输入聚焦本人具体原创作品与使用媒介、期限、排他条件，判断作品交付与使用范围如何改变商业报价；交付权利条件对应的价格情景，而非通用产品价格带。

## AI-HIVE 接入与执行分工

- 当前 Agent：作品计价因素、可比条件和报价情景分析。
- 本地／文件工具（先确认实际可用）：作品查看与价格计算仅在相应工具真实可用时进行。
- AI-HIVE 图片／视频环节：默认不需要媒体生成，不为调用模型而额外制作素材。
- 不可直接承诺：不生成虚假成交依据，不把生成新图等同于对原作权利的确认。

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

- 仅提供作品交易的商业定价思路，不作版权法律鉴定或收藏投资估值
- 不代售作品、转让权利或承诺价格被市场接受

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-creative-work-pricing&utm_content=ai-hive-advisor-creative-work-pricing)
