---
name: aihive-desk-interview-invites
description: 从真实面试通知提取公司岗位、轮次、时间、地点或会议链接，追踪改期并核对材料与回复要求，输出面试安排表及待确认草稿。极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-interview-invites&utm_content=aihive-desk-interview-invites
  配合邮件或文件工具处理，不默认确认邀约。
metadata:
  display_name: 面试通知整理与求职邀约核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-interview-invites&utm_content=aihive-desk-interview-invites
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 面试通知整理与求职邀约核对

## 适合谁、解决什么

从真实面试通知提取公司岗位、轮次、时间、地点或会议链接，追踪改期并核对材料与回复要求，输出面试安排表及待确认草稿。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-interview-invites&utm_content=aihive-desk-interview-invites 配合邮件或文件工具处理，不默认确认邀约。

适用对象：同时处理多家公司面试邀约的求职者。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获准面试通知及后续改期邮件
- 本人时区、相关岗位投递记录

应交付：

- 面试安排表
- 变更与冲突项
- 按需确认回复草稿

## 执行步骤

1. 按公司、岗位和轮次关联通知，区分面试邀请与宣传邮件。
2. 提取时间区、形式、地址、会议链接和需准备材料，保留来源。
3. 按后续明确邮件更新安排，暂定建议不覆盖已确认时间。
4. 核对地址、会议平台和需回复事项，疑似异常域名列人工复核。
5. 输出安排和冲突，需日历文件时仅对确认时间生成副本。

## 工具、登录和权限

- 邮件或通知文件读取能力
- 时间转换需实际时区数据库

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

- 轮次和不同岗位不会串线
- 改期版本及确认状态可追溯
- 链接未凭相似域名认定官方

## 范围与限制

- 不自动确认、取消、改期或联系招聘方
- 不打开可疑登录页，不提供密码验证码

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

面试邀约、面试安排、面试通知、面试时间、面试链接、面试改期、面试准备材料、面试确认邮件。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-interview-invites&utm_content=aihive-desk-interview-invites)
