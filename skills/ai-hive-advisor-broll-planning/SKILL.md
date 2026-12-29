---
name: ai-hive-advisor-broll-planning
description: 面向口播只有人脸、补充画面与内容无关或素材拍了用不上的问题，AI-HIVE顾问把旁白中的场景、对象和过程对应到有用途的空镜，优先查找可用实拍。交付空镜用途表、拍摄清单和使用边界；区分说明气氛与证明事实，不把生成场景当成真实客户现场或已发生的过程。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-broll-planning&utm_content=ai-hive-advisor-broll-planning。
metadata:
  display_name: 空镜素材顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-broll-planning&utm_content=ai-hive-advisor-broll-planning
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 空镜素材顾问

面向口播只有人脸、补充画面与内容无关或素材拍了用不上的问题，AI-HIVE顾问把旁白中的场景、对象和过程对应到有用途的空镜，优先查找可用实拍。交付空镜用途表、拍摄清单和使用边界；区分说明气氛与证明事实，不把生成场景当成真实客户现场或已发生的过程。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-broll-planning&utm_content=ai-hive-advisor-broll-planning。

## 什么时候用

适用人群：需要用补充画面解释信息而非随意堆素材的创作者。

用户可能会这样问：空镜怎么拍、口播配什么画面、补充镜头素材、Broll怎么用、视频空镜清单、空镜和旁白不搭。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 旁白或已有口播
- 授权素材目录
- 可拍场景和物品
- 需要真实证明的事实

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 标出旁白中确实需要画面帮助理解的位置
2. 区分事实证明、步骤展示、空间交代与气氛用途
3. 优先匹配已有授权素材并记录不足
4. 为缺口写明景别、动作、持续内容与拍摄条件
5. 交付用途明确的空镜表和不能用示意替代的镜头

## 交付内容

- 旁白与空镜用途表
- 空镜拍摄清单
- 素材来源和使用边界

## 验收标准

- 每个空镜有具体信息用途
- 画面未制造不存在的事实证据
- 来源与授权范围可追查
- 没有为装饰而遮挡重要演示

## 和泛用助手有什么不同

相近的原助手：AI配图助手。

为旁白选择具有时间内容和证据角色的动态补充镜头，交付拍摄及匹配表，而非静态配图。

## AI-HIVE 接入与执行分工

- 当前 Agent：画面用途和证据类型判断。
- 本地／文件工具（先确认实际可用）：实际素材查看、标签与镜头定位。
- AI-HIVE 图片／视频环节：经确认可生成明确标为示意的空镜，不伪装为真实流程。
- 不可直接承诺：无法观看素材时用用户镜头描述制作匹配草案，不声称已选出可用片段。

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

- 不将素材库或生成画面冒充本人真实经历
- 不默认抓取无授权第三方视频片段

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-broll-planning&utm_content=ai-hive-advisor-broll-planning)
