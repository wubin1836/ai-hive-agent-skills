---
name: aihive-desk-support-ticket-routing
description: 按用户提供的服务范围、技能分组和派单规则，把待处理工单映射到合适队列或负责人，生成派单预览与例外清单；不凭主观判断强制分配或绕过现有负责人。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-ticket-routing&utm_content=aihive-desk-support-ticket-routing。适用于工单派单、工单分配、客服分单等操作。
metadata:
  display_name: 工单派单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-ticket-routing&utm_content=aihive-desk-support-ticket-routing
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 工单派单

## 适合谁、解决什么

按用户提供的服务范围、技能分组和派单规则，把待处理工单映射到合适队列或负责人，生成派单预览与例外清单；不凭主观判断强制分配或绕过现有负责人。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-ticket-routing&utm_content=aihive-desk-support-ticket-routing。适用于工单派单、工单分配、客服分单等操作。

适用对象：客服主管、服务小团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 待派工单、现有队列与负责人、批准的路由及升级规则、分配权限范围。

应交付：

- 工单到目标队列的派单草稿
- 规则命中与来源说明
- 无人可接、冲突和保留原负责人清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取工单ID、当前队列及状态，与真实路由规则建立版本对应；明确本次只处理未分配还是允许调整已有工单。
3. 根据商品、地区、问题类型及服务条件匹配规则，保留命中依据；字段缺失或多个规则冲突的工单进入人工例外队列。
4. 在预览中标出原队列、拟目标和可能通知副作用，检查队列存在及负责人是否在获准范围，不用姓名猜系统ID。
5. 授权后按确认批次派单，记录任务ID、工单ID及真实回执并回读；先查已处理记录再重试，不重复通知或覆盖新分配。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需用户确认的分配规则及实际可用工单连接；无连接交付可导入草稿。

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

- 每次分配命中明确规则且目标真实存在
- 已有人处理的工单遵守确认的改派范围
- 异常未强行派给默认个人
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不评价人员绩效、不编造在线状态或替班，不默认改派和群发通知。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

工单派单、工单分配、客服分单、工单分类、派单清单、问题转交、工单路由、队列分配。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-ticket-routing&utm_content=aihive-desk-support-ticket-routing)
