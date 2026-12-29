---
name: aihive-desk-calendar-conflicts
description: 读取指定日历或ICS，展开重复事件并按时区检查冲突，结合通勤缓冲列出可用时段。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-calendar-conflicts&utm_content=aihive-desk-calendar-conflicts
  可配合宿主日历工具执行，默认不移动、取消或邀请任何日程。适用于日程冲突、空闲时间等操作。
metadata:
  display_name: 日程冲突检查与空闲时段整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-calendar-conflicts&utm_content=aihive-desk-calendar-conflicts
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 日程冲突检查与空闲时段整理

## 适合谁、解决什么

读取指定日历或ICS，展开重复事件并按时区检查冲突，结合通勤缓冲列出可用时段。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-calendar-conflicts&utm_content=aihive-desk-calendar-conflicts 可配合宿主日历工具执行，默认不移动、取消或邀请任何日程。适用于日程冲突、空闲时间等操作。

适用对象：同时管理工作、家庭和个人日历的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定日历或ICS
- 检查区间、工作时间和缓冲规则

应交付：

- 冲突事件对照表
- 有条件的空闲时段列表

## 执行步骤

1. 确认纳入的日历、时区和检查日期，仅读取必要事件。
2. 展开重复规则与例外，按实际实例处理取消和改期。
3. 区分忙碌、空闲、全天和暂定状态，不默认全天事件占满时间。
4. 将用户给定通勤与准备缓冲纳入区间求交及空闲计算。
5. 列明冲突双方和可用时段的约束，不擅自选择牺牲哪个事件。

## 工具、登录和权限

- 日历读取接口或标准ICS解析能力
- 无法读取的日历必须声明未覆盖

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

- 夏令时及跨午夜处理正确
- 重复日程例外未漏算
- 缓冲时间与真实事件分别可见

## 范围与限制

- 不自动改期、取消、邀请或发消息
- 私人日程输出可用忙闲代替敏感标题

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

日程冲突、时间冲突、空闲时间、日历查重叠、约会撞期、日程重叠、空闲时段、日历忙闲。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-calendar-conflicts&utm_content=aihive-desk-calendar-conflicts)
