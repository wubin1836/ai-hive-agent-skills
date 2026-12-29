---
name: ai-hive-advisor-talking-head-jumpcuts
description: 面向口播有口误、重复和长停顿却不知怎样剪得自然的用户，AI-HIVE顾问对照原始语音与画面，选择完整语义段并检查口型、手势和环境声接点。交付删留时间表、跳剪接点和必要遮盖方案；保留真实讲话意思，不把不同语境拼成新承诺，也不以连续切碎语音追求机械流畅。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-talking-head-jumpcuts&utm_content=ai-hive-advisor-talking-head-jumpcuts。
metadata:
  display_name: 口播跳剪顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-talking-head-jumpcuts&utm_content=ai-hive-advisor-talking-head-jumpcuts
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 口播跳剪顾问

面向口播有口误、重复和长停顿却不知怎样剪得自然的用户，AI-HIVE顾问对照原始语音与画面，选择完整语义段并检查口型、手势和环境声接点。交付删留时间表、跳剪接点和必要遮盖方案；保留真实讲话意思，不把不同语境拼成新承诺，也不以连续切碎语音追求机械流畅。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-talking-head-jumpcuts&utm_content=ai-hive-advisor-talking-head-jumpcuts。

## 什么时候用

适用人群：想删口误重复但担心跳剪突兀或句意改变的口播剪辑者。

用户可能会这样问：口播跳剪、口播删口误、重复说话怎么剪、跳剪太突兀、口播停顿剪辑、口播剪点。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 授权原始口播
- 实际转写及时间码或可用转写条件
- 需要保留的说法和语气
- 允许使用的实拍补充画面

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 把口误、重述与有意义停顿分开标记
2. 选择表达完整且事实正确的一版语句
3. 在真实音画中核对呼吸、音节、手势与环境声接点
4. 为不可自然拼接处选择保留、补录或授权空镜
5. 交付非破坏性删留表并检查拼接后语义

## 交付内容

- 原片删留时间表
- 跳剪接点与处理建议
- 拼接语义检查

## 验收标准

- 删留区间可回指原片
- 否定词和限定条件没有被误剪
- 接点不切断关键音节
- 前后画面和声音衔接经过实际核对或标待验

## 和泛用助手有什么不同

相近的原助手：长视频切片助手。

在同一口播内部选择重述版本并处理音节和口型接点，不从长视频中挑独立短片主题。

## AI-HIVE 接入与执行分工

- 当前 Agent：重述选择、语义连续和剪点决策。
- 本地／文件工具（先确认实际可用）：真实音视频读取、ASR或提供转写、时间轴编辑工具。
- AI-HIVE 图片／视频环节：不编造AI-HIVE原生跳剪、补音或口型修复接口。
- 不可直接承诺：没有编辑工具则交付EDL式删留表；没有原声不能伪造精确剪点。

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

- 不将多个语境拼接成说话人未表达的观点
- 无原声和原片时不声称已验证口型或剪点

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-talking-head-jumpcuts&utm_content=ai-hive-advisor-talking-head-jumpcuts)
