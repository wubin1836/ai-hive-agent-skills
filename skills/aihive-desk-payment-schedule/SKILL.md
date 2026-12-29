---
name: aihive-desk-payment-schedule
description: 把已经确认的付款申请、到期日和审批状态整理成日期批次表，列缺材料、未批准与重复安排项，供财务人工排期。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-schedule&utm_content=aihive-desk-payment-schedule。适用于付款排期、付款计划、到期付款等操作。
metadata:
  display_name: 付款排期整理与日期冲突表
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-schedule&utm_content=aihive-desk-payment-schedule
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 付款排期整理与日期冲突表

## 适合谁、解决什么

把已经确认的付款申请、到期日和审批状态整理成日期批次表，列缺材料、未批准与重复安排项，供财务人工排期。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-schedule&utm_content=aihive-desk-payment-schedule。适用于付款排期、付款计划、到期付款等操作。

适用对象：出纳、应付会计、财务负责人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已确认付款申请及到期日、有效审批状态、既有付款排期和付款结果、用户指定批次规则。

应交付：

- 按日期批次整理的付款候选表
- 重复安排与未满足前置项清单
- 分币种批次金额汇总

## 执行步骤

1. 明确本轮排期范围和批次规则，不自行确定供应商优先级或资金调配策略。
2. 按付款申请号连接审批、到期和实际付款记录，已支付与取消项排除候选。
3. 检查重复批次、缺到期日、未批准及材料缺项，分别标可核对和待处理状态。
4. 按用户指定日期规则分批并计算金额，输出待财务确认版本及未排入原因。

## 工具、登录和权限

- 可读取付款清单和状态，具备日期与精确金额计算能力。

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

- 同一付款申请不被重复放入多个批次。
- 已付款与取消记录不进入待付金额。
- 批次合计按币种分开，不代表银行账户余额足够。

## 范围与限制

- 不决定支付先后、承诺付款日期、发起转账或评估资金充足性。
- 排期草案不等于审批或支付授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

付款排期、付款计划、到期付款、付款日历、付款批次、待付清单、资金日期、排期核对。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-schedule&utm_content=aihive-desk-payment-schedule)
