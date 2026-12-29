---
name: aihive-desk-weekly-report-merge
description: 把团队提交的多份周报按项目和事项合并，保留完成证据、阻塞与下周计划的来源，形成可复核汇总表和汇报稿。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-weekly-report-merge&utm_content=aihive-desk-weekly-report-merge。适用于周报汇总、团队周报、周报合并等操作。
metadata:
  display_name: 团队周报汇总与事项去重
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-weekly-report-merge&utm_content=aihive-desk-weekly-report-merge
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 团队周报汇总与事项去重

## 适合谁、解决什么

把团队提交的多份周报按项目和事项合并，保留完成证据、阻塞与下周计划的来源，形成可复核汇总表和汇报稿。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-weekly-report-merge&utm_content=aihive-desk-weekly-report-merge。适用于周报汇总、团队周报、周报合并等操作。

适用对象：项目助理、部门主管、团队负责人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 本周成员周报、项目或任务编号、汇总模板、统计区间及允许共享的内容范围。

应交付：

- 项目事项级周报汇总表
- 带来源的部门周报文档
- 缺报冲突与待协调事项清单

## 执行步骤

1. 固定本周范围和提交名单，记录每份周报的作者、版本和时间，旧周内容不当新进展。
2. 优先按项目任务编号归并事项，无编号的相似描述只生成候选，不强行合并。
3. 分开已完成、进行中、阻塞与计划；自报完成和验收证据分别呈现。
4. 按模板生成汇总表与稿件，所有关键数字和结论保留到原周报的定位。

## 工具、登录和权限

- 可读取文档表格并生成可编辑汇总文件。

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

- 同一事项多人提及不重复计成果或金额。
- 成员未提供的进度百分比和完成结论不补写。
- 缺报与确实无进展分开，汇总覆盖范围清楚。

## 范围与限制

- 不据周报评价个人绩效、自动派任务或向老板发送汇报。
- 不同意见和状态冲突原样保留待确认，不替团队作结论。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

周报汇总、团队周报、周报合并、部门周报、工作进度、重复事项、周报来源、待协调事项。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-weekly-report-merge&utm_content=aihive-desk-weekly-report-merge)
