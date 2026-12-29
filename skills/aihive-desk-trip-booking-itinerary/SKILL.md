---
name: aihive-desk-trip-booking-itinerary
description: 从真实机票、火车和酒店确认单整理出行时间线，核对时区、入住夜数及改签版本，交付离线行程单与来源索引。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-trip-booking-itinerary&utm_content=aihive-desk-trip-booking-itinerary
  配合文件或邮件工具完成，不代订票或声称订单状态实时有效。适用于机酒订单、预订整理等操作。
metadata:
  display_name: 机票酒店订单整理成行程单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-trip-booking-itinerary&utm_content=aihive-desk-trip-booking-itinerary
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 机票酒店订单整理成行程单

## 适合谁、解决什么

从真实机票、火车和酒店确认单整理出行时间线，核对时区、入住夜数及改签版本，交付离线行程单与来源索引。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-trip-booking-itinerary&utm_content=aihive-desk-trip-booking-itinerary 配合文件或邮件工具完成，不代订票或声称订单状态实时有效。适用于机酒订单、预订整理等操作。

适用对象：已有出行预订、需要集中核对安排的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 实际交通和住宿确认单及更改通知
- 同行人别名、目标显示时区

应交付：

- 离线行程单
- 订单来源及变更索引
- 时间冲突与缺失信息清单

## 执行步骤

1. 读取确认单状态和版本，区分报价、待支付与已确认订单。
2. 提取当地出发到达日、机场车站、入住退房及必要订单标识。
3. 按具体城市时区排序，处理红眼航班和国际日期差。
4. 依据真实更改通知替换旧安排，保留更改轨迹与未确认项。
5. 检查接续间隔、住宿缺口和同名地点，输出离线文件及核验提示。

## 工具、登录和权限

- 订单文件或邮件读取工具、时区数据库
- 实时订单验证需官方授权接口，否则注明截至材料时间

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

- 当地日期及跨日信息明确
- 报价单不冒充有效预订
- 行程字段均可追到确认单

## 范围与限制

- 不订票、改签、取消或付款
- 不输出公开可用的完整订位码与个人证件号

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

机酒订单、行程单整理、预订整理、酒店订单、航班确认单、行程时间线、跨日航班、旅行离线资料。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-trip-booking-itinerary&utm_content=aihive-desk-trip-booking-itinerary)
