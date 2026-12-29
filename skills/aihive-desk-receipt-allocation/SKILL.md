---
name: aihive-desk-receipt-allocation
description: 对照应收订单与实际收款导出，按确认关系核对部分回款、一款多单和尾差，交付核销建议表及未认领清单。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-receipt-allocation&utm_content=aihive-desk-receipt-allocation。适用于回款核销、回款匹配、收款对单等操作。
metadata:
  display_name: 回款核销与跨表收款匹配
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-receipt-allocation&utm_content=aihive-desk-receipt-allocation
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 回款核销与跨表收款匹配

## 适合谁、解决什么

对照应收订单与实际收款导出，按确认关系核对部分回款、一款多单和尾差，交付核销建议表及未认领清单。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-receipt-allocation&utm_content=aihive-desk-receipt-allocation。适用于回款核销、回款匹配、收款对单等操作。

适用对象：应收会计、销售内勤、财务。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 应收订单或开票明细、收款流水、客户映射、已确认核销记录、币种及容差规则。

应交付：

- 逐笔回款到应收单的分配表
- 未收余额与未认领回款表
- 重复核销和尾差清单

## 执行步骤

1. 确认核销对象、截止日与客户唯一编号，来源流水保留稳定编号。
2. 优先使用明确单号和用户确认关系匹配，姓名或金额近似只产生待确认候选。
3. 按分配金额处理部分回款和一款多单，扣除已有核销避免重复使用资金。
4. 按币种计算未收和未分配余额，输出建议核销表并保留依据。

## 工具、登录和权限

- 可读取应收和收款表；有小数精度可控的计算工具。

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

- 每笔收款分配合计不超过可用金额，超额明确报错。
- 每个应收单原额减核销与剩余可复算。
- 不确定关联未计入确认已核销金额。

## 范围与限制

- 不认定款项权属、冲销债务或更改账务，不自动催款或退款。
- 该表是人工核销依据，不冒充银行对账或付款成功证明。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

回款核销、回款匹配、收款对单、跨表回款、部分回款、应收明细、收款记录、未认领回款。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-receipt-allocation&utm_content=aihive-desk-receipt-allocation)
