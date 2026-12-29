---
name: aihive-desk-shipment-exception-register
description: 从授权物流记录中整理停滞、退回、地址问题等异常件，关联订单和客户已有反馈，形成待核实处理清单与时间线；不把无更新直接判为丢件，也不默认催件投诉。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipment-exception-register&utm_content=aihive-desk-shipment-exception-register。适用于快递异常、物流异常、催件登记等操作。
metadata:
  display_name: 快递异常登记
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipment-exception-register&utm_content=aihive-desk-shipment-exception-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 快递异常登记

## 适合谁、解决什么

从授权物流记录中整理停滞、退回、地址问题等异常件，关联订单和客户已有反馈，形成待核实处理清单与时间线；不把无更新直接判为丢件，也不默认催件投诉。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipment-exception-register&utm_content=aihive-desk-shipment-exception-register。适用于快递异常、物流异常、催件登记等操作。

适用对象：客服、电商商家、履约团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定运单与订单表、真实物流轨迹或导出、用户已有反馈、批准异常判定规则。

应交付：

- 异常运单登记表
- 物流时间线与来源索引
- 需补充查询及处理建议清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按运单号和快递公司关联订单，读取真实轨迹及查询时点，区分分包、换单和返回件，单号格式完整保留。
3. 依据批准规则识别长时间无更新、派送失败或退回等状态，保留平台原文和规则命中，不能把无数据当丢件。
4. 对照客户已有反馈，区分平台已确认问题与客户陈述，列出需补充的签收、地址或客服查询信息，不自行联系第三方。
5. 按任务ID输出登记批次；获准更新台账或创建查询工单后保存真实ID与回执，先查原运单已有处理记录，避免重复催件或投诉。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅查询用户授权运单；实时轨迹能力以当前实际工具为准。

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

- 异常类型有真实轨迹或明确判定规则支持
- 未知、延误和已确认丢失分开
- 运单与订单关联正确且查询时点可见
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认催件、投诉、赔付或退款，不保证物流最终状态或责任归属。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

快递异常、物流异常、催件登记、快递停滞、包裹丢失、物流跟进、异常件、快递延误。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipment-exception-register&utm_content=aihive-desk-shipment-exception-register)
