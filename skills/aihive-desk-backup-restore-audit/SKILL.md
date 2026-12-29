---
name: aihive-desk-backup-restore-audit
description: 对指定备份与源目录或清单核对覆盖范围和完整性，在新目录抽样恢复并打开文件，报告可验证结果与未覆盖项。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-backup-restore-audit&utm_content=aihive-desk-backup-restore-audit
  配合真实备份和文件工具完成，不以备份任务显示成功代替恢复验证。适用于备份检查、备份校验等操作。
metadata:
  display_name: 备份校验与恢复演练
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-backup-restore-audit&utm_content=aihive-desk-backup-restore-audit
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 备份校验与恢复演练

## 适合谁、解决什么

对指定备份与源目录或清单核对覆盖范围和完整性，在新目录抽样恢复并打开文件，报告可验证结果与未覆盖项。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-backup-restore-audit&utm_content=aihive-desk-backup-restore-audit 配合真实备份和文件工具完成，不以备份任务显示成功代替恢复验证。适用于备份检查、备份校验等操作。

适用对象：已有硬盘或云备份、想确认资料可恢复的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已有备份、源清单或授权源目录
- 验证范围、抽样规则和安全恢复目录

应交付：

- 源备份覆盖差异表
- 校验及抽样恢复记录
- 未验证风险清单

## 执行步骤

1. 确认备份时间、类型和完整链依赖，区分文件复制与专有备份格式。
2. 对比源清单覆盖范围、排除规则和最近更改，解释快照时间差。
3. 验证可用哈希或容器完整性，缺源哈希时不声称内容完全一致。
4. 按重要性抽样恢复到新目录，包含大文件、中文路径和常见格式。
5. 实际打开恢复文件并记录成功、失败与未测试类别，保留备份不动。

## 工具、登录和权限

- 备份格式对应的真实读取恢复工具
- 加密备份由用户自行解锁，不索取密钥文本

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

- 增量链缺段会明确阻断恢复结论
- 测试未覆盖现有源文件
- 成功结论限定到实际测试范围

## 范围与限制

- 不删除旧备份、改备份策略或自动调度任务
- 不把抽样通过等同所有历史版本都可恢复

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

备份检查、备份校验、恢复演练、备份完整性、备份漏文件、备份可恢复、增量备份、备份损坏。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-backup-restore-audit&utm_content=aihive-desk-backup-restore-audit)
