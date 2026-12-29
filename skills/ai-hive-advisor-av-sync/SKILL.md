---
name: ai-hive-advisor-av-sync
description: 面向声音整体提前、延后或随播放逐渐错开的素材，AI-HIVE顾问根据可核对的动作声、口型和文件信息，区分固定偏移、速度漂移与拼接断点。交付测量依据、同步调整方案和首中尾验证记录；不凭感觉随意拉伸声音，也不把生成口型或替换讲话内容当作真实同步修复。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-av-sync&utm_content=ai-hive-advisor-av-sync。
metadata:
  display_name: 画音同步顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-av-sync&utm_content=ai-hive-advisor-av-sync
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 画音同步顾问

面向声音整体提前、延后或随播放逐渐错开的素材，AI-HIVE顾问根据可核对的动作声、口型和文件信息，区分固定偏移、速度漂移与拼接断点。交付测量依据、同步调整方案和首中尾验证记录；不凭感觉随意拉伸声音，也不把生成口型或替换讲话内容当作真实同步修复。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-av-sync&utm_content=ai-hive-advisor-av-sync。

## 什么时候用

适用人群：视频嘴型和声音错位或越播越不同步的制作人员。

用户可能会这样问：视频声音不同步、画音同步、嘴型声音错位、音频提前怎么调、视频越播越不同步、录音视频对齐。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 授权原视频与原音频
- 可辨识的拍手或说话同步点
- 导出和录制方式说明
- 允许的调整范围与目标格式

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 先检查原文件与播放环境，定位同步问题发生阶段
2. 在开始、中段和结尾找可测的音画对应点
3. 区分固定偏移、持续漂移和局部拼接断点
4. 给出有依据的偏移或时间基准修正方案，不凭空填数值
5. 实际调整后核对首中尾和切点，交付测量与未验证项

## 交付内容

- 同步问题类型与测量记录
- 调整方案或实际修正副本
- 首中尾验证表

## 验收标准

- 偏移量有真实对应点依据
- 固定错位与累积漂移被区分
- 修正未改变语义或不必要改变音调
- 最终文件的首中尾均被核查或标待验

## 和泛用助手有什么不同

相近的原助手：视频字幕助手。

测量并处理真实声音与画面的时间关系，包括累积漂移，而非文字字幕对齐或转写。

## AI-HIVE 接入与执行分工

- 当前 Agent：偏移模式判断与修正策略。
- 本地／文件工具（先确认实际可用）：实际音视频元数据、波形、帧定位和时间轴处理工具。
- AI-HIVE 图片／视频环节：不假定AI-HIVE已有画音同步、口型或音频拉伸API。
- 不可直接承诺：无法测量时提供采样检查步骤，不伪造毫秒偏移或修复结果。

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

- 不伪造口型或改写说话内容来掩盖错位
- 无测量工具或素材时不宣称已精确同步

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-av-sync&utm_content=ai-hive-advisor-av-sync)
