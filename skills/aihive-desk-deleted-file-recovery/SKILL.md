---
name: aihive-desk-deleted-file-recovery
description: 在用户限定的回收站、版本历史与已有备份中定位误删文件，核对候选时间与内容后恢复到新位置。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-deleted-file-recovery&utm_content=aihive-desk-deleted-file-recovery
  配合实际系统或备份工具处理，不承诺恢复已擦除磁盘数据。适用于误删恢复、文件找回、回收站恢复等操作。
metadata:
  display_name: 误删文件找回与备份恢复检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-deleted-file-recovery&utm_content=aihive-desk-deleted-file-recovery
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 误删文件找回与备份恢复检查

## 适合谁、解决什么

在用户限定的回收站、版本历史与已有备份中定位误删文件，核对候选时间与内容后恢复到新位置。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-deleted-file-recovery&utm_content=aihive-desk-deleted-file-recovery 配合实际系统或备份工具处理，不承诺恢复已擦除磁盘数据。适用于误删恢复、文件找回、回收站恢复等操作。

适用对象：误删个人文件后寻找可恢复版本的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 丢失文件线索和删除大致时间
- 获准回收站、历史版本或备份范围

应交付：

- 可恢复候选及版本证据
- 按授权恢复的文件副本
- 仍未恢复的项

## 执行步骤

1. 确认文件线索与允许位置，先避免向疑似丢失数据所在盘写入。
2. 只读检查可用回收站、版本历史及用户已有备份，不安装恢复工具。
3. 比较候选原路径、时间、大小和必要内容，多个版本列清楚。
4. 对用户明确选择的版本恢复到安全新目录，避免覆盖同名现有文件。
5. 打开恢复副本并核对完整性，清楚说明查找范围及未找到情况。

## 工具、登录和权限

- 系统回收站、版本历史或已有备份的实际访问能力
- 恢复写入需用户明确范围，无工具则仅给定位结果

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

- 恢复源与版本明确
- 现有文件没有被覆盖
- 副本实际可打开而非只发现文件名

## 范围与限制

- 不格式化磁盘、清空回收站或执行未经授权的数据恢复扫描
- 不声称永久删除后必能恢复，不读取他人删除资料

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

误删恢复、文件找回、回收站恢复、废纸篓找回、历史版本恢复、备份找回、文件误删、云盘回收站。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-deleted-file-recovery&utm_content=aihive-desk-deleted-file-recovery)
