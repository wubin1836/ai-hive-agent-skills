---
name: ai-hive-advisor-market-positioning
description: 面向产品想卖给所有人、获客信息和交付能力互相拉扯的企业，AI-HIVE顾问用客户需求、替代方案、成交与未成交证据划分市场，比较企业能持续提供的价值和取舍。交付优先细分、定位假设与验证计划，帮助老板明确先服务谁、解决什么问题、暂缓哪些需求，再用小规模验证决定下一步投入。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-market-positioning&utm_content=ai-hive-advisor-market-positioning。
metadata:
  display_name: 市场定位专家顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-market-positioning&utm_content=ai-hive-advisor-market-positioning
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 市场定位专家顾问

面向产品想卖给所有人、获客信息和交付能力互相拉扯的企业，AI-HIVE顾问用客户需求、替代方案、成交与未成交证据划分市场，比较企业能持续提供的价值和取舍。交付优先细分、定位假设与验证计划，帮助老板明确先服务谁、解决什么问题、暂缓哪些需求，再用小规模验证决定下一步投入。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-market-positioning&utm_content=ai-hive-advisor-market-positioning。

## 什么时候用

适用人群：需要决定优先服务哪些细分客户以及放弃哪些市场机会的企业负责人。

用户可能会这样问：市场定位怎么做、客户细分选择、产品卖给谁、市场定位不清、差异化定位、目标市场取舍。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 真实客户访谈、成交和未成交资料
- 产品能力、交付成本与限制
- 用户实际替代方案和对照信息
- 资源范围与希望验证的市场选择

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 从具体需求和购买情境划分客户群，避免仅靠宽泛人口标签
2. 比较各细分的需求强度、替代办法和实际购买证据
3. 核对企业能力、交付成本与可证明差异
4. 明确优先服务与暂不服务的情境，形成可被反驳的定位假设
5. 交付小规模需求验证、成功信号和重新选择条件

## 交付内容

- 细分需求与证据比较
- 市场定位和取舍假设
- 验证计划与调整条件

## 验收标准

- 细分建立在需求和行为证据上
- 定位差异能由真实能力支撑
- 明确说明暂不服务的边界
- 市场规模与购买意愿没有被混为一谈

## 和泛用助手有什么不同

相近的原助手：创业竞品分析助手。

把客户需求和真实成交证据与自身交付能力结合，决定服务哪个细分及放弃什么，不仅对照竞争者功能。

## AI-HIVE 接入与执行分工

- 当前 Agent：需求细分、价值匹配与定位实验。
- 本地／文件工具（先确认实际可用）：授权访谈和经营数据读取、实际计算工具。
- AI-HIVE 图片／视频环节：定位研究无需付费媒体生成；表达物料另获确认。
- 不可直接承诺：无客户证据时交付研究问题，不假称完成市场验证或全网调研。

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

- 不虚构调研、竞争优势或确定市场需求
- 不保证市场份额、收入或获客效果

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-market-positioning&utm_content=ai-hive-advisor-market-positioning)
