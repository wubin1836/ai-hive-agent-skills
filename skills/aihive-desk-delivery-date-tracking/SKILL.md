---
name: aihive-desk-delivery-date-tracking
description: 对照采购订单、供应商确认交期和实际到货记录，按订单行列出待交数量、延期及未确认交期，便于跟单复核。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-delivery-date-tracking&utm_content=aihive-desk-delivery-date-tracking。适用于交期跟踪、交期预警、订单延期等操作。
metadata:
  display_name: 交期跟踪与逾期订单清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-delivery-date-tracking&utm_content=aihive-desk-delivery-date-tracking
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 交期跟踪与逾期订单清单

## 适合谁、解决什么

对照采购订单、供应商确认交期和实际到货记录，按订单行列出待交数量、延期及未确认交期，便于跟单复核。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-delivery-date-tracking&utm_content=aihive-desk-delivery-date-tracking。适用于交期跟踪、交期预警、订单延期等操作。

适用对象：采购跟单、生产计划、供应链助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 采购订单行、确认交期及变更、实际收货记录、取消量、统计基准日和提前关注窗口。

应交付：

- 订单行级交期跟踪表
- 待交逾期和未定交期清单
- 原承诺与最新确认交期对照

## 执行步骤

1. 以订单号和行号识别需求，确认数量单位，分开原交期、最新承诺和请求变更。
2. 汇入已确认收货及取消量，部分交货逐批记录，退货影响按用户规则处理。
3. 计算未交数量，仅针对未完成部分判定逾期，尚未接受的延期不改基准。
4. 生成按供应商和需用日期分组的跟单清单及沟通草稿。

## 工具、登录和权限

- 可读取订单、交期与收货导出；持续预警需真实调度器与授权。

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

- 订购量减有效收货减取消与待交量一致。
- 未确认延期不静默覆盖原承诺日期。
- 已全部交付的订单不继续统计待交逾期量。

## 范围与限制

- 不代供应商承诺交期、不改采购订单或自动发送催货消息。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

交期跟踪、交期预警、订单延期、采购跟单、未交订单、分批交货、承诺交期、到货进度。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-delivery-date-tracking&utm_content=aihive-desk-delivery-date-tracking)
