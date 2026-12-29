---
name: aihive-desk-goods-receipt-check
description: 对照订单、送货单及实际签收明细，核对物料规格、数量、批次和未明附件，列短交、超交与错料待确认项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-goods-receipt-check&utm_content=aihive-desk-goods-receipt-check。适用于收货核对、送货单核对、到货差异等操作。
metadata:
  display_name: 收货核对与送货单差异
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-goods-receipt-check&utm_content=aihive-desk-goods-receipt-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 收货核对与送货单差异

## 适合谁、解决什么

对照订单、送货单及实际签收明细，核对物料规格、数量、批次和未明附件，列短交、超交与错料待确认项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-goods-receipt-check&utm_content=aihive-desk-goods-receipt-check。适用于收货核对、送货单核对、到货差异等操作。

适用对象：仓管、采购助理、验收经办人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 采购订单、送货单、现场签收或点收记录、单位换算、容差规则与批次要求。

应交付：

- 订单送货实际收货对照表
- 短交超交与规格差异清单
- 无法匹配的到货记录

## 执行步骤

1. 明确收货基准单和订单行号，送货申报数量与实际点收数量分别保留。
2. 按物料编码、规格和批次关联记录，无单号或多候选项不强行匹配。
3. 按用户确认单位与容差比较订购、送货和实际数量，分批收货累计核对。
4. 输出差异和原单位置，照片只能作附件证据，未提供现场结果不视为验收完成。

## 工具、登录和权限

- 可读取相关表单；扫描送货单需实际OCR与数字复核。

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

- 送货单数量不自动替代实际点收数量。
- 分批累计不重复计收，同名异规格分别核对。
- 超出容差有依据，缺容差不默认可以接受。

## 范围与限制

- 不判定质量合格、签收、退货或更新库存；核对表不等于正式验收。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

收货核对、送货单核对、到货差异、短交超交、采购收货、物料批次、到货数量、签收记录。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-goods-receipt-check&utm_content=aihive-desk-goods-receipt-check)
