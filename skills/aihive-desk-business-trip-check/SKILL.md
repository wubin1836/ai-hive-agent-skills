---
name: aihive-desk-business-trip-check
description: 对照出差审批、交通住宿订单和会议安排，检查人员、日期、城市及附件缺项，交付可确认的差旅行程表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-business-trip-check&utm_content=aihive-desk-business-trip-check。适用于出差核对、出差材料等操作。
metadata:
  display_name: 差旅行程核对与出差材料归集
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-business-trip-check&utm_content=aihive-desk-business-trip-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 差旅行程核对与出差材料归集

## 适合谁、解决什么

对照出差审批、交通住宿订单和会议安排，检查人员、日期、城市及附件缺项，交付可确认的差旅行程表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-business-trip-check&utm_content=aihive-desk-business-trip-check。适用于出差核对、出差材料等操作。

适用对象：出差员工、行政、部门助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 出差审批、获授权交通住宿订单、会议时间地点、公司差旅材料要求。

应交付：

- 按日期整理的差旅行程表
- 日期地点及人员冲突清单
- 报销或备案附件缺项表

## 执行步骤

1. 提取订单人员、出发到达时间、入住退房与确认状态，时区和跨日分别标注。
2. 对照批准行程及会议时间，检查重叠、城市不符和住宿空档。
3. 将机票改签、取消和新版订单串联，只使用当前有效订单形成行程。
4. 按用户的备案清单索引附件，证件和订单凭证链接限制在授权范围。

## 工具、登录和权限

- 可读取用户提供的订单与附件；无需默认接入订票或地图服务。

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

- 行程使用有效订单，已取消单不作出行安排。
- 跨日及跨时区时间明确，不默认所有时间为本地时间。
- 缺资料只标缺项，不推断订单已付款或可登乘。

## 范围与限制

- 不购票、订房、改签或判断费用可报销；任何交易需具体授权。
- 不保证交通衔接和签证等资格，实时变化需获准渠道确认。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

出差核对、差旅行程、出差材料、行程冲突、机酒核对、出差审批、差旅附件、行程确认。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-business-trip-check&utm_content=aihive-desk-business-trip-check)
