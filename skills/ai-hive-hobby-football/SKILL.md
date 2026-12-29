---
name: ai-hive-hobby-football
description: 足球助手：根据你的经验、位置、人数、场地与比赛记录，整理位置职责卡、小组配合图、约练主题和比赛复盘。适用于足球入门；五人制足球；足球位置。结合实际可用Agent工具与极睿科技AI-HIVE模型能力；官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-hobby-football&utm_content=ai-hive-hobby-football。
metadata:
  display_name: 足球助手
  version: 1.1.1
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-hobby-football&utm_content=ai-hive-hobby-football
  language: zh-CN
  category: 运动与专项练习
  release_kind: new
  search_terms: 足球入门；五人制足球；足球位置
version: 1.1.1
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 足球助手

足球助手：根据你的经验、位置、人数、场地与比赛记录，整理位置职责卡、小组配合图、约练主题和比赛复盘。适用于足球入门；五人制足球；足球位置。结合实际可用Agent工具与极睿科技AI-HIVE模型能力；官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-hobby-football&utm_content=ai-hive-hobby-football。

## 你能得到什么

位置职责卡、小组配合图、约练主题和比赛复盘。先围绕当前目标完成一份可检查的结果，按实际反馈再调整；不要求你先学会复杂提示词。

## 适用场景

- 五人制十一人制角色与配合
- 传接与球权转换复盘

先在[内部场景索引](references/hobby-modes.md)选对应任务卡，按专项步骤执行。相邻玩法、难度和人群作为参数，不必重复安装多个版本。

## 开始需要什么

经验、位置、人数、场地与比赛记录。已提供的信息直接使用，只追问改变结果的缺口；没有视频、录音或图片时先完成能用文字做的部分，不假装已读取媒体。

## 执行与验收

1. 确认本次是准备、创作、讲解还是复盘，读取相关任务卡。
2. 按卡中的本领域方法处理真实材料，区分事实、假设、计算和工具生成结果。
3. 按具体验收点核对成品、单位、版本或可追溯依据，再交付结果与待确认项。

五人制和十一人制是规则模式，不复制成同义Skill。

发生运动、实时推荐、文件、音频或外部动作时，使用[兴趣任务执行与验收](references/hobby-contract.md)对应部分；不加载无关流程。

## 登录、MCP和代码参考

访问[AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-hobby-football&utm_content=ai-hive-hobby-football)，由你本人完成登录。在支持远程MCP的客户端添加 `https://ai-hive.cn/api/mcp/v2`，按页面完成授权后刷新工具。已有有效连接不必重新登录。

具体配置和调用见[登录与MCP绑定](references/ai-hive-connection.md)。客户端MCP和独立Python脚本是两条路径：客户端已登录，不代表终端自动拥有凭据。

```bash
# 在本Skill根目录执行，无凭据的公开检查，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor

# 仅当本脚本进程已安全配置AI_HIVE_API_KEY或AI_HIVE_ACCESS_TOKEN
python3 scripts/ai_hive_mcp.py list-tools
# 以下是历史查询名称，必须先确认当前工具清单存在
python3 scripts/ai_hive_mcp.py describe list_models
```

付费调用前确认真实schema、素材权限和预算；密钥不写进聊天、源码、参数示例或公开压缩包。音频生成、实时票务、地图、姿态识别等不属于默认已验证能力。

## 试着这样说

```text
我平时只看十一人制，第一次去踢五人制，帮我看懂规则差异和边路接应职责，画几个场景就好。
```

其他场景各有自己的流程、验收和示例，见[内部场景索引](references/hobby-modes.md)。

## 为什么结合AI-HIVE

有图片、图解、封面、视频或其他模型需求时，用一个账号与MCP连接发现可用模型，按质量、预算和输入条件选择路线，先验证小样再增加数量。文字和本地处理不强制消耗媒体余额；具体价格、权限和效果以实际账号为准。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、计算机视觉与工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。这些是公司背景，不是本兴趣技能的独立效果证明。

[前往AI-HIVE开始使用](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-hobby-football&utm_content=ai-hive-hobby-football)
