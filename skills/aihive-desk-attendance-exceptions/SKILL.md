---
name: aihive-desk-attendance-exceptions
description: 合并打卡、排班、请假与补卡记录，按员工和日期列出待复核的考勤异常，附原始时间与冲突原因。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-attendance-exceptions&utm_content=aihive-desk-attendance-exceptions。适用于补卡核对等操作。
metadata:
  display_name: 考勤异常汇总与补卡核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-attendance-exceptions&utm_content=aihive-desk-attendance-exceptions
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 考勤异常汇总与补卡核对

## 适合谁、解决什么

合并打卡、排班、请假与补卡记录，按员工和日期列出待复核的考勤异常，附原始时间与冲突原因。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-attendance-exceptions&utm_content=aihive-desk-attendance-exceptions。适用于补卡核对等操作。

适用对象：人事、部门主管、考勤专员。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 考勤导出表、排班表、审批通过的请假和补卡记录、统计时段与公司考勤规则。

应交付：

- 员工日期级考勤异常表
- 补卡前后状态对照
- 原记录来源与待确认清单

## 执行步骤

1. 确认时区、班次归属日、迟到阈值和跨夜班规则，保留原始打卡时间。
2. 按员工编号与班次匹配打卡，处理多次打卡、设备重复及跨日记录。
3. 关联获批请假和补卡，以审批状态区分已解决、待审批与缺凭据异常。
4. 导出异常明细及部门汇总，列出规则不明或记录不足项供人事复核。

## 工具、登录和权限

- 可读取相关导出表；规则由用户提供或确认。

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

- 跨夜班不被拆成两天漏打卡。
- 补卡与请假仅在人员、日期及状态相符时抵消异常。
- 汇总人数和异常次数均可回查明细。

## 范围与限制

- 异常是待复核信号，不直接作旷工、扣薪或纪律决定。
- 不自动改考勤或通知员工；在线回写需连接器和具体授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

考勤异常、补卡核对、漏打卡、迟到汇总、考勤月报、打卡记录、跨夜班、异常考勤。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-attendance-exceptions&utm_content=aihive-desk-attendance-exceptions)
