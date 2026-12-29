---
name: aihive-desk-after-sales-evidence
description: 按订单把聊天、物流、商品照片和售后记录整理成来源清晰的时间线与证据包，指出缺失环节和互相矛盾信息；不伪造证据或自动提交申诉。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-after-sales-evidence&utm_content=aihive-desk-after-sales-evidence。适用于售后证据、退货举证、纠纷材料等操作。
metadata:
  display_name: 售后证据整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-after-sales-evidence&utm_content=aihive-desk-after-sales-evidence
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 售后证据整理

## 适合谁、解决什么

按订单把聊天、物流、商品照片和售后记录整理成来源清晰的时间线与证据包，指出缺失环节和互相矛盾信息；不伪造证据或自动提交申诉。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-after-sales-evidence&utm_content=aihive-desk-after-sales-evidence。适用于售后证据、退货举证、纠纷材料等操作。

适用对象：客服、商家、售后团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定订单号、授权聊天与售后材料、物流记录、用户要求的材料模板。

应交付：

- 按订单分组的证据包与索引
- 事件时间线和事实来源表
- 缺失材料与矛盾项清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 以真实订单号匹配材料，记录原文件、时间及取得方式，保留原件校验值；无法证明归属的图片标记未关联。
3. 按下单、沟通、发货、签收、申请与处理串联时间线，区分用户陈述、系统状态和可见实物证据。
4. 选取满足模板要求的材料，在副本上做必要隐私遮挡并保留对应关系；不得裁掉改变语义的上下文或修饰损坏程度。
5. 以任务ID生成证据目录和缺件报告；如另行授权提交，记录目标工单、实际文件和真实提交回执，超时先查原工单状态。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 只使用用户授权材料；时间和来源不明的证据明确降低可信度。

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

- 每份证据可回到订单与原件
- 陈述、推断和系统事实分开标识
- 脱敏副本未改变证据含义且原件保留
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不提供裁决保证，不代作法律判断，不默认申诉、退款或联系买家。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

售后证据、退货举证、纠纷材料、售后截图、订单证据、聊天证据、退换货材料、售后归档。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-after-sales-evidence&utm_content=aihive-desk-after-sales-evidence)
