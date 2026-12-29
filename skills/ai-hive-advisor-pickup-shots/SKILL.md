---
name: ai-hive-advisor-pickup-shots
description: 面向粗剪缺镜头、步骤看不懂或转场接不上的用户，AI-HIVE顾问将现有素材与叙事需要逐项对应，区分必须真实补拍、可用已有素材和可以删减的内容。交付最小补拍单、连续性参考和验收点，减少整条重拍；不会用生成画面伪造产品能力或把没有拍到的动作当已发生。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-pickup-shots&utm_content=ai-hive-advisor-pickup-shots。
metadata:
  display_name: 短视频补拍顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-pickup-shots&utm_content=ai-hive-advisor-pickup-shots
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 短视频补拍顾问

面向粗剪缺镜头、步骤看不懂或转场接不上的用户，AI-HIVE顾问将现有素材与叙事需要逐项对应，区分必须真实补拍、可用已有素材和可以删减的内容。交付最小补拍单、连续性参考和验收点，减少整条重拍；不会用生成画面伪造产品能力或把没有拍到的动作当已发生。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-pickup-shots&utm_content=ai-hive-advisor-pickup-shots。

## 什么时候用

适用人群：已有粗剪但缺少关键展示镜头、希望最少补拍的创作者。

用户可能会这样问：短视频补拍、缺镜头怎么办、视频补拍清单、粗剪缺素材、最少补拍、补拍连续性。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 粗剪或镜头清单
- 目标脚本和真实产品信息
- 现有可复用素材
- 补拍时间、场地和人员限制

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 对照粗剪找出理解或事实证明所必需的缺口
2. 先检索授权现有素材，排除能复用或可删的缺口
3. 为剩余问题确定最小真实补拍镜头
4. 记录机位、光线、服装、物品状态和前后接点
5. 交付按场地集中拍摄的清单与通过标准

## 交付内容

- 最小补拍镜头单
- 连续性参考与接点说明
- 优先级及镜头验收表

## 验收标准

- 每个补拍镜头对应明确缺口
- 补拍数量未被无理由扩张
- 产品状态与前后镜头一致
- 真实演示与可选示意素材区分清楚

## 和泛用助手有什么不同

相近的原助手：视频剪辑助手。

以粗剪的证据和叙事缺口为输入，输出最少需要重新拍摄的镜头及连续性要求，不负责全片剪辑。

## AI-HIVE 接入与执行分工

- 当前 Agent：叙事缺口、素材复用与补拍排序。
- 本地／文件工具（先确认实际可用）：实际粗剪观看、素材检索和帧定位工具。
- AI-HIVE 图片／视频环节：经确认可生成标明用途的示意补充，不替代需真实证明的镜头。
- 不可直接承诺：缺原片或素材检索能力时根据用户镜头表给补拍方案，不假称完成剪辑。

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

- 不以生成素材冒充真实测试、操作或客户现场
- 没有观看粗剪时不编造缺口时间码

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-pickup-shots&utm_content=ai-hive-advisor-pickup-shots)
