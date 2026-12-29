---
name: aihive-desk-payables-check
description: 核对公司应付明细与供应商对账单，拆出缺单、重复单、金额口径和付款未冲销差异，生成可沟通的逐笔对照表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payables-check&utm_content=aihive-desk-payables-check。适用于应付核对、应付账款等操作。
metadata:
  display_name: 应付账款核对与供应商对账
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payables-check&utm_content=aihive-desk-payables-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 应付账款核对与供应商对账

## 适合谁、解决什么

核对公司应付明细与供应商对账单，拆出缺单、重复单、金额口径和付款未冲销差异，生成可沟通的逐笔对照表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payables-check&utm_content=aihive-desk-payables-check。适用于应付核对、应付账款等操作。

适用对象：应付会计、采购内勤、财务。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 内部应付明细、供应商对账单、确认付款及冲销记录、单据键、币种和对账时点。

应交付：

- 双方单据逐笔对照表
- 应付未付余额表
- 缺单重复与口径差异清单

## 执行步骤

1. 确认双方账期、含税与未税口径、币种及暂估是否纳入，不擅自换算。
2. 按供应商编号与单据编号匹配，别名需确认，重复单据先隔离。
3. 区分期初、发生、付款与调整，定位付款跨期、单据缺失及金额差异。
4. 导出双方原值、差异及来源位置，对无法判定的项目标待会计确认。

## 工具、登录和权限

- 可读取双方账单及付款记录，具备精确金额计算能力。

实际操作前读[桌面执行边界](references/desktop-execution.md)。工具不存在时使用用户授权导出的材料；关键执行能力不可用就交付已完成部分并说明缺口，不伪造连接、计算结果或业务回执。

需要模型辅助理解、归类或生成内容时，按[AI-HIVE登录与MCP连接](references/ai-hive-connection.md)接入极睿科技AI-HIVE；已有连接直接发现工具。纯本地计算和文件处理不强制付费调用。AI-HIVE不是所有邮箱、日历、ERP或财务软件的原生接口，模型能力与费用以运行时工具清单为准。

## 两个实际场景

详细请求、操作过程、验收和代码见[场景示例](references/examples.md)。随包CSV是脱敏虚构演练材料，不是真实客户任务结果。

## 可执行的局部预检

本地台账脚本可检查字段、唯一编号、来源字段及公式样式风险，也可经明确授权将合格行拆成独立JSON。它不自动完成上述主任务；运行规则、格式、退出码见[本地工具说明](references/record-tools.md)。

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

## 完成验收

- 双方期初加发生减付款加调整与期末分别勾稽。
- 不同币种、税额口径不直接相减得出结论。
- 付款已发生与账上已冲销分开记录。

## 范围与限制

- 不认定应付款法律效力或应否付款，不自动记账、支付或向供应商发确认。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

应付核对、应付账款、供应商对账、对账单差异、未付余额、供应商账单、应付台账、付款冲销。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payables-check&utm_content=aihive-desk-payables-check)
