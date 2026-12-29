---
name: aihive-desk-aging-schedule
description: 按用户选定的起算日、到期日和区间，对未结往来计算账龄及逾期天数，输出分层余额和日期缺失项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-aging-schedule&utm_content=aihive-desk-aging-schedule。适用于账龄统计、账龄表、逾期账款等操作。
metadata:
  display_name: 账龄统计与逾期明细
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-aging-schedule&utm_content=aihive-desk-aging-schedule
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 账龄统计与逾期明细

## 适合谁、解决什么

按用户选定的起算日、到期日和区间，对未结往来计算账龄及逾期天数，输出分层余额和日期缺失项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-aging-schedule&utm_content=aihive-desk-aging-schedule。适用于账龄统计、账龄表、逾期账款等操作。

适用对象：应收应付会计、财务负责人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 未结往来明细、已确认核销余额、账单或到期日期、统计基准日、账龄区间与币种。

应交付：

- 单据级账龄及逾期表
- 客户或供应商账龄区间汇总
- 缺日期和负余额异常表

## 执行步骤

1. 确认账龄从发生日还是到期日起算，账龄与逾期两个口径分别定义。
2. 使用截止日未结余额，按稳定单号排除重复记录，不以原始开票额代替余额。
3. 计算天数并按不重叠区间归档，未来到期、缺日期和负余额分栏。
4. 输出单据到汇总的明细链路，按币种分别合计并记录边界规则。

## 工具、登录和权限

- 有可靠未结余额和基准日期；具备日期和金额计算能力。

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

- 每笔有效余额恰好归入一个区间，区间合计等于总体。
- 边界日如30、60、90天归类不重叠。
- 账龄长不自动等同逾期或坏账。

## 范围与限制

- 不决定坏账计提、追债、信用额度或自动催收，不作债务法律判断。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

账龄统计、账龄表、逾期账款、应收账龄、应付账龄、账龄区间、未结余额、到期日。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-aging-schedule&utm_content=aihive-desk-aging-schedule)
