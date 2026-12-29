---
name: aihive-desk-training-attendance
description: 核对计划参训名单、签到和补训记录，按课程输出出席状态、缺失凭据及待补训名单，区分出席与考核通过。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-training-attendance&utm_content=aihive-desk-training-attendance。适用于培训签到、培训台账等操作。
metadata:
  display_name: 培训签到核对与补训名单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-training-attendance&utm_content=aihive-desk-training-attendance
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 培训签到核对与补训名单

## 适合谁、解决什么

核对计划参训名单、签到和补训记录，按课程输出出席状态、缺失凭据及待补训名单，区分出席与考核通过。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-training-attendance&utm_content=aihive-desk-training-attendance。适用于培训签到、培训台账等操作。

适用对象：培训专员、行政、部门助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 课程批次、应参训名单、签到与补训记录、迟到早退判定规则及考核记录（如需）。

应交付：

- 课程人员级签到核对表
- 待补训及签到异常名单
- 完成率口径说明

## 执行步骤

1. 确认课程批次和应参训范围，以员工编号关联记录，重名不自动合并。
2. 核对签到时间、重复打卡及缺签，使用用户明确规则识别有效出席。
3. 关联补训和考核记录，分别记录已出席、已补训、考核状态。
4. 按指定口径计算完成率，列缺少凭据的人员及可回查原记录。

## 工具、登录和权限

- 签到表可读取；图片签到需OCR或人工可读检查能力。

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

- 分母为确认的应参训范围，不把旁听人员混入。
- 签到不自动等同培训合格或获证。
- 补训只抵对应课程或确认的替代批次。

## 范围与限制

- 不伪造签到、成绩、证书或培训合规记录。
- 不自动处罚、通知或安排补训，发消息需具体授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

培训签到、补训名单、培训台账、签到核对、参训名单、培训完成率、课程记录、缺席汇总。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-training-attendance&utm_content=aihive-desk-training-attendance)
