---
name: aihive-desk-custom-order-brief
description: 把客户聊天、参考样式和规格要求整理成可逐项确认的定制需求单，保留尺寸单位、数量、版本和禁改项，标记未决选择与改稿冲突，不把草稿视为客户已确认。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-custom-order-brief&utm_content=aihive-desk-custom-order-brief。适用于定制确认单、客户需求单等操作。
metadata:
  display_name: 定制需求确认
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-custom-order-brief&utm_content=aihive-desk-custom-order-brief
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 定制需求确认

## 适合谁、解决什么

把客户聊天、参考样式和规格要求整理成可逐项确认的定制需求单，保留尺寸单位、数量、版本和禁改项，标记未决选择与改稿冲突，不把草稿视为客户已确认。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-custom-order-brief&utm_content=aihive-desk-custom-order-brief。适用于定制确认单、客户需求单等操作。

适用对象：定制商家、设计工作室、个体服务者。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权客户需求记录、定制对象及规格模板、参考材料、已有确认版本。

应交付：

- 逐项待确认的定制需求单
- 需求版本与变更对照表
- 缺失尺寸、材料和授权范围清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 关联客户项目和既有确认版本，按来源时间整理需求，区分参考偏好、明确要求、制作限制和客户未确认建议。
3. 逐项记录尺寸及测量方向、材料、颜色、数量和交付内容，缺单位或取舍冲突必须列待确认，不从参考图估实际尺寸。
4. 对后续变更建立原值、新值及来源，明确哪些影响已批准版本，参考素材权利不明时标注不能直接复用。
5. 按任务ID交付确认单草稿；用户明确授权发送或记录确认后保存真实消息或记录回执，确认状态只能来自客户真实反馈，未知状态不重复发送。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅使用用户选定沟通和参考材料；需要客户确认的事项不能由智能体代签。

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

- 尺寸方向、单位和版本无歧义或已标待确认
- 参考偏好和制作确认项分开
- 变更可回到原要求及客户明确消息
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认接单、报价、收款、投产或联系客户，不承诺参考图可直接商用。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

定制需求、定制确认单、客户需求单、定制尺寸、打样确认、定制订单、需求变更、制作要求。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-custom-order-brief&utm_content=aihive-desk-custom-order-brief)
