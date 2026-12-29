---
name: aihive-desk-mail-timeline
description: 将同一事项的邮件与附件按时间整理，分开记录已发生事件、对方承诺和本人请求，保留原文定位与时间区。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-timeline&utm_content=aihive-desk-mail-timeline
  配合宿主邮件或文件工具完成，不作法律责任判断。适用于邮件往来、邮件时间线等操作。
metadata:
  display_name: 邮件往来时间线与承诺记录
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-timeline&utm_content=aihive-desk-mail-timeline
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 邮件往来时间线与承诺记录

## 适合谁、解决什么

将同一事项的邮件与附件按时间整理，分开记录已发生事件、对方承诺和本人请求，保留原文定位与时间区。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-timeline&utm_content=aihive-desk-mail-timeline 配合宿主邮件或文件工具完成，不作法律责任判断。适用于邮件往来、邮件时间线等操作。

适用对象：需要复盘售后、租房或报名往来的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 特定事项的邮件线程或EML文件
- 事件范围、本人地址

应交付：

- 可回查时间线
- 承诺与待办对照表
- 原始材料索引

## 执行步骤

1. 按用户给定事项筛选原始邮件，保留消息ID和附件关联。
2. 解析原始时区与发送时间，引用旧文与新回复分别识别。
3. 逐条提取事件、承诺人、条件和日期，仅保留原文支持内容。
4. 合并重复引用，不合并互相矛盾的承诺，标记变更顺序。
5. 导出时间线和材料索引，附缺失邮件导致的证据断点。

## 工具、登录和权限

- 可读取邮件原文及附件的工具
- 时间字段解析与结构化导出能力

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

- 事件日期与邮件发送日区分
- 承诺附原文定位和前提
- 重复引用未被计为新事件

## 范围与限制

- 不判断违约、责任或诉讼胜算
- 不改写原件，不对外发送证据包

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

邮件往来、邮件时间线、往来记录、邮件证据整理、承诺记录、售后邮件、原邮件定位、沟通经过。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-timeline&utm_content=aihive-desk-mail-timeline)
