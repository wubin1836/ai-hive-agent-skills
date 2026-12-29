---
name: ai-hive-advisor-profit-leakage
description: 每笔单看似赚钱，利润却被返工、赠送和退款一点点吃掉？整理经营中反复出现的例外费用，帮助你区分必要服务投入、可减少的重复工作和需要核实的损失。结合
  AI-HIVE 按需制作培训图示，形成改善顺序，而不是一味削减影响客户体验的必要开支。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-profit-leakage&utm_content=ai-hive-advisor-profit-leakage。
metadata:
  display_name: 利润漏损排查顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-profit-leakage&utm_content=ai-hive-advisor-profit-leakage
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 利润漏损排查顾问

每笔单看似赚钱，利润却被返工、赠送和退款一点点吃掉？整理经营中反复出现的例外费用，帮助你区分必要服务投入、可减少的重复工作和需要核实的损失。结合 AI-HIVE 按需制作培训图示，形成改善顺序，而不是一味削减影响客户体验的必要开支。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-profit-leakage&utm_content=ai-hive-advisor-profit-leakage。

## 什么时候用

适用人群：怀疑返工、退款和例外让利润流失的老板。

用户可能会这样问：公司利润漏在哪里、返工成本太高、退款损失分析、免费改稿不赚钱、隐形成本排查、经营费用浪费。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 近三个月返工、退款、补发与赠送记录
- 人工工时、采购和物流单价依据
- 正常服务范围与例外批准记录
- 用户体验底线和可调整流程范围

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 将例外分为返工、补偿、闲置及重复投入，区分已支出与机会估算
2. 用订单或项目标识去重，避免退款和原收入冲减被重复算损失
3. 计算频次与可核实成本，单独列出没有依据的估算
4. 抽取高频流程断点，比较预防成本与历史例外成本
5. 给出小范围修复试验、责任人和客户体验保护指标

## 交付内容

- 利润漏损项目与证据清单
- 高频例外的流程根因假设
- 两周改善试验与复测表

## 验收标准

- 成本项有数量与单价依据
- 重复事件已去重
- 实际支出与机会成本分开
- 改善不以隐藏质量问题为代价

## 和泛用助手有什么不同

相近的原助手：经营数据复盘助手。

不做一般业绩总结，而以返工、补发等经营例外为输入，交付去重的漏损台账和流程修复试验。

## AI-HIVE 接入与执行分工

- 当前 Agent：例外分类、流程改进设计。
- 本地／文件工具（先确认实际可用）：表格去重与成本汇总。
- AI-HIVE 图片／视频环节：按需生成内部流程培训图示。
- 不可直接承诺：自行读取公司账务或对员工做责任认定。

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

- 不把正常赔付和必要服务自动判定为浪费
- 未经调查不得认定员工侵占、欺诈或个人责任

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-profit-leakage&utm_content=ai-hive-advisor-profit-leakage)
