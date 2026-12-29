---
name: aihive-desk-leave-register
description: 把请假导出记录整理为人员级台账，区分申请、批准、撤回与销假，标出重复区间和时长口径差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-leave-register&utm_content=aihive-desk-leave-register。适用于请假台账、假期登记、请假记录等操作。
metadata:
  display_name: 请假台账整理与审批状态核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-leave-register&utm_content=aihive-desk-leave-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 请假台账整理与审批状态核对

## 适合谁、解决什么

把请假导出记录整理为人员级台账，区分申请、批准、撤回与销假，标出重复区间和时长口径差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-leave-register&utm_content=aihive-desk-leave-register。适用于请假台账、假期登记、请假记录等操作。

适用对象：人事、行政、部门助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 请假与销假记录、员工编号、工作日历、假别和时长计算规则、统计截止日。

应交付：

- 带审批状态的请假台账
- 重叠与时长差异清单
- 假别和部门汇总表

## 执行步骤

1. 统一员工编号、申请单号与状态，按版本时间保留申请变更链。
2. 使用指定工作日历和时长单位计算区间，保留来源系统的原始时长。
3. 核对撤回、拒绝及销假记录，识别重复单据和同人重叠区间。
4. 输出获批口径与申请口径分开的汇总及差异，不自行合并不同假别。

## 工具、登录和权限

- 可读取导出记录与工作日历，假别及换算规则可获得。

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

- 撤回和拒绝记录不计入已批准休假合计。
- 小时与天数转换有明确规则，不擅设一天八小时。
- 台账状态可回溯到申请单号与截止时间。

## 范围与限制

- 不代审批或推断请假原因；医疗等敏感附件默认不纳入台账。
- 不提供假期法定资格判断或自动扣薪。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

请假台账、假期登记、请假记录、请假审批、销假记录、重复请假、请假时长、休假汇总。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-leave-register&utm_content=aihive-desk-leave-register)
