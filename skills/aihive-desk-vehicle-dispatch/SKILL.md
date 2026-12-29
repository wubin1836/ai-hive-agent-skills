---
name: aihive-desk-vehicle-dispatch
description: 合并用车申请、车辆可用状态和司机班表，核对人车撞期及申请缺项，输出待确认派车表，不代替调度决策。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-vehicle-dispatch&utm_content=aihive-desk-vehicle-dispatch。适用于用车排班、派车单、车辆调度等操作。
metadata:
  display_name: 用车排班与派车冲突核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-vehicle-dispatch&utm_content=aihive-desk-vehicle-dispatch
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 用车排班与派车冲突核对

## 适合谁、解决什么

合并用车申请、车辆可用状态和司机班表，核对人车撞期及申请缺项，输出待确认派车表，不代替调度决策。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-vehicle-dispatch&utm_content=aihive-desk-vehicle-dispatch。适用于用车排班、派车单、车辆调度等操作。

适用对象：行政、车队调度、后勤。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 用车申请、车辆编号与座位数、已确认司机班表、维护停用时段、预计行程和缓冲要求。

应交付：

- 用车申请与派车对照表
- 车辆司机冲突清单
- 待确认派车单

## 执行步骤

1. 核对用车时间、出发目的地及人数，缺预计返回时间的申请单列。
2. 按确认行程区间和缓冲比较车辆及司机重叠，排除维护停用时段。
3. 检查座位需求和用户提供的驾驶资格适用范围，不推断个人能力。
4. 生成未发布派车表，保留无法安排原因及原申请编号。

## 工具、登录和权限

- 具备现有车辆资料与调度导出；路线时间仅用用户确认值或实际可用地图工具。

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

- 同车或司机无未说明的时间重叠。
- 派车数量和座位满足确认人数，缺字段不填猜测。
- 未来维护、停用和既定任务未被忽略。

## 范围与限制

- 不保证道路安全或交通可达性，不代签派车或自动通知司机。
- 不依据敏感属性决定司机安排。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

用车排班、派车单、车辆调度、司机排班、用车申请、车辆冲突、派车台账、用车时间。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-vehicle-dispatch&utm_content=aihive-desk-vehicle-dispatch)
