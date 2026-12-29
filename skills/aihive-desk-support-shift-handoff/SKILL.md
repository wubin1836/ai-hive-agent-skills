---
name: aihive-desk-support-shift-handoff
description: 从指定客服会话和工单整理未结事项、最后承诺、待补材料及升级原因，形成换班可用的交接清单，防止漏回复或重复处理，不包含人员排班。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-shift-handoff&utm_content=aihive-desk-support-shift-handoff。适用于客服交接、待办交接、未结工单等操作。
metadata:
  display_name: 客服交接
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-shift-handoff&utm_content=aihive-desk-support-shift-handoff
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 客服交接

## 适合谁、解决什么

从指定客服会话和工单整理未结事项、最后承诺、待补材料及升级原因，形成换班可用的交接清单，防止漏回复或重复处理，不包含人员排班。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-shift-handoff&utm_content=aihive-desk-support-shift-handoff。适用于客服交接、待办交接、未结工单等操作。

适用对象：客服、门店值班、售后团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 本次班次工单与会话导出、工单状态、已批准服务时限、交接模板。

应交付：

- 按优先级分组的未结交接清单
- 承诺、待补材料及下一步来源表
- 状态冲突和疑似重复工单清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 限定班次与队列，按工单ID关联会话和订单，核对最新状态；已结束工单仅在有明确未完成事项时提示复核。
3. 提取最后一次对客户的承诺、需要谁补什么材料和已有升级记录，时间使用原始时区和来源，不凭情绪词猜紧急程度。
4. 依据已批准时限和服务规则排序，区分客户待回复、内部待处理与状态不明，保留重复工单关联但不擅自关闭。
5. 按任务ID生成交接包；获准写入交接备注时记录工单ID、真实回执并回读，防止多次执行重复追加；不默认发送客户消息。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 必须提供或可读真实工单状态，服务时限只能采用已批准规则。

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

- 未结事项可定位最新工单状态和消息
- 承诺时间及处理人有明确来源
- 重复工单、等待方和不确定状态清晰分开
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不安排员工班次、不默认接管或关闭工单，不代客作退款决定。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

客服交接、待办交接、未结工单、客服换班、工单交接、客户待回复、交接清单、售后进度。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-shift-handoff&utm_content=aihive-desk-support-shift-handoff)
