---
name: aihive-desk-mail-actions
description: 从选定邮件中提取本人需要做的事、提交物和截止日期，保留线程来源并输出可导入任务工具的清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-actions&utm_content=aihive-desk-mail-actions
  配合宿主邮件读取和导出能力执行，不自动创建提醒或发送材料。适用于邮件待办、邮件任务等操作。
metadata:
  display_name: 邮件待办提取与截止日期核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-actions&utm_content=aihive-desk-mail-actions
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 邮件待办提取与截止日期核对

## 适合谁、解决什么

从选定邮件中提取本人需要做的事、提交物和截止日期，保留线程来源并输出可导入任务工具的清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-actions&utm_content=aihive-desk-mail-actions 配合宿主邮件读取和导出能力执行，不自动创建提醒或发送材料。适用于邮件待办、邮件任务等操作。

适用对象：需要从学校、物业和服务邮件整理办事事项的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定邮件或获准线程
- 本人身份、目标任务格式

应交付：

- 任务清单或CSV
- 截止依据与待确认项

## 执行步骤

1. 限定邮件范围并识别哪些事项明确面向本人。
2. 提取动作、提交物、办理入口和期限，区分通知日期与截止日期。
3. 对相对日期结合邮件时间和时区换算，歧义保留原句。
4. 用来源消息及事项建立稳定键，合并同一任务后续更正。
5. 输出任务文件；写入任务应用前单独列明将新增的事项。

## 工具、登录和权限

- 邮件原文读取能力
- 生成任务文件需对应格式支持，实时写入需授权接口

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

- 任务均有原邮件定位
- 后来延期覆盖时保留变更证据
- 没有把他人任务归到本人

## 范围与限制

- 默认只导出，不创建提醒、提交材料或发送回复
- 缺失负责人、时区和期限时不自行补全

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

邮件待办、邮件任务、截止日期提取、邮件转清单、材料提交期限、学校通知、邮件行动项、待办导入。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-actions&utm_content=aihive-desk-mail-actions)
