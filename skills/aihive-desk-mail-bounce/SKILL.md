---
name: aihive-desk-mail-bounce
description: 读取真实退信通知、投递状态码和邮件头，区分地址错误、附件限制、临时拒收及认证问题，给出可验证的处理步骤。可通过极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-bounce&utm_content=aihive-desk-mail-bounce
  配合宿主工具检查，不冒称已恢复投递。适用于邮件退信、退信原因等操作。
metadata:
  display_name: 邮件退信原因排查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-bounce&utm_content=aihive-desk-mail-bounce
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 邮件退信原因排查

## 适合谁、解决什么

读取真实退信通知、投递状态码和邮件头，区分地址错误、附件限制、临时拒收及认证问题，给出可验证的处理步骤。可通过极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-bounce&utm_content=aihive-desk-mail-bounce 配合宿主工具检查，不冒称已恢复投递。适用于邮件退信、退信原因等操作。

适用对象：发送报名、求职或材料邮件失败的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 原始退信通知或EML
- 发送时间、目标地址的必要部分

应交付：

- 错误码与原因证据
- 分优先级排障步骤
- 需要服务商处理的项

## 执行步骤

1. 提取退信中的最终收件人、状态码、诊断文本及发生时间。
2. 区分临时4类状态与永久5类状态，并检查是否只影响部分收件人。
3. 结合附件大小和邮件头定位证据，缺服务端日志则限定结论。
4. 给出最小验证步骤，避免连续重发引起限流或重复投递。
5. 明确哪些问题需账号持有人或邮箱管理员处理。

## 工具、登录和权限

- 退信原文或邮件头读取能力
- 需要核实厂商限制时使用官方文档读取工具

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

- 诊断引用真实退信字段
- 未把所有拒收归因于垃圾邮件
- 没有声称测试邮件已经送达

## 范围与限制

- 不修改DNS、账号安全配置或自动重发
- 不要求用户提供密码、验证码或完整凭据

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

邮件退信、退信原因、发不出去、邮箱拒收、附件过大退信、地址不存在、投递失败、退信代码。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-bounce&utm_content=aihive-desk-mail-bounce)
