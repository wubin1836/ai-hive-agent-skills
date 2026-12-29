---
name: aihive-desk-chat-order-register
description: 从用户提供的聊天记录提取已明确的商品、规格、数量和收货信息，区分咨询、改单与确认订单，生成待核实订单表及来源索引，不代下单或认定收款。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-chat-order-register&utm_content=aihive-desk-chat-order-register。适用于聊天订单、订单登记、微信接单等操作。
metadata:
  display_name: 聊天订单登记
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-chat-order-register&utm_content=aihive-desk-chat-order-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 聊天订单登记

## 适合谁、解决什么

从用户提供的聊天记录提取已明确的商品、规格、数量和收货信息，区分咨询、改单与确认订单，生成待核实订单表及来源索引，不代下单或认定收款。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-chat-order-register&utm_content=aihive-desk-chat-order-register。适用于聊天订单、订单登记、微信接单等操作。

适用对象：私域商家、个体卖家、客服。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定范围聊天导出或截图、商品SKU表、订单字段模板、已存在订单清单。

应交付：

- 带确认状态的订单登记草稿
- 订单字段到消息的来源索引
- 改单、缺地址和重复订单待确认表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按会话与时间串联原始消息，保留订单号或会话标识；将咨询、意向和明确确认分开，截图缺上下文时不推断成交。
3. 用SKU表核对商品、颜色、尺寸和数量，按时间处理后续改单；地址和联系方式仅取本次订单明确提供的信息。
4. 以已有订单号或经确认的会话加商品组合查重，对多单同名、撤回和取消分别标记；收款截图只能作附件，不能自动视为到账。
5. 输出登记草稿与待核实项；用户批准写入后记录任务ID、目标行或订单ID及真实回执，状态不明先回查，不重复创建。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅处理用户选定聊天，不读取其他会话或凭据。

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

- 每单可定位确认消息与最近一次改单
- 咨询和未确认意向未计作正式订单
- SKU数量及地址缺失项明确标注
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不代下单、扣款、发货或群发确认，不将付款声明视为支付系统回执。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

聊天订单、订单登记、微信接单、聊天转订单、私信接单、订单汇总、客户下单、接单表。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-chat-order-register&utm_content=aihive-desk-chat-order-register)
