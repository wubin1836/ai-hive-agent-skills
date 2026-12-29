---
name: aihive-desk-timetable-calendar
description: 将真实课表按学期起始周、节次时间和单双周规则转换为ICS，处理停课与调课例外并附课程核对表。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-timetable-calendar&utm_content=aihive-desk-timetable-calendar
  可配合宿主表格或识别工具执行，不默认订阅或写入日历。适用于课表导入、课表日历等操作。
metadata:
  display_name: 课表导入日历与单双周排课
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-timetable-calendar&utm_content=aihive-desk-timetable-calendar
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 课表导入日历与单双周排课

## 适合谁、解决什么

将真实课表按学期起始周、节次时间和单双周规则转换为ICS，处理停课与调课例外并附课程核对表。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-timetable-calendar&utm_content=aihive-desk-timetable-calendar 可配合宿主表格或识别工具执行，不默认订阅或写入日历。适用于课表导入、课表日历等操作。

适用对象：学生、家长和参加课程培训的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 课表文件或截图
- 学期第一周日期、节次表及停调课通知

应交付：

- 课程ICS
- 逐周课程核对表
- 缺失规则清单

## 执行步骤

1. 读取实际课表；截图识别需可用OCR并人工核对课程数字。
2. 确认第一教学周、节次起止和时区，不能从当前星期猜学期。
3. 展开周次区间和单双周，区分教学周与自然周。
4. 加入明确的停课、补课和换教室例外，生成稳定课程实例。
5. 导出ICS并抽查首周、单双周、假期周及学期末的日期。

## 工具、登录和权限

- 课表格式读取及ICS生成能力
- 图片输入需实际OCR；缺失时要求可读课表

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

- 第一教学周映射正确
- 单双周与例外有实测样例
- 事件总数与逐周课表一致

## 范围与限制

- 不推测学校调休规则，不自动开启提醒
- 课表更正仅依据用户或学校实际通知

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

课表导入、课表日历、单双周课表、课程提醒、学期日历、课程ICS、节次换时间、停课调课。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-timetable-calendar&utm_content=aihive-desk-timetable-calendar)
