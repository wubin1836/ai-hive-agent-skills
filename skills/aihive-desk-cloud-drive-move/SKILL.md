---
name: aihive-desk-cloud-drive-move
description: 对指定网盘目录盘点真实文件，区分云文档、占位文件和普通文件，生成迁移清单并核对传输完整性。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-cloud-drive-move&utm_content=aihive-desk-cloud-drive-move
  配合已授权网盘工具处理，不声称具有任意网盘原生互传接口。适用于网盘搬家、网盘迁移、网盘下载等操作。
metadata:
  display_name: 网盘搬家清单与传输完整性核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-cloud-drive-move&utm_content=aihive-desk-cloud-drive-move
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 网盘搬家清单与传输完整性核对

## 适合谁、解决什么

对指定网盘目录盘点真实文件，区分云文档、占位文件和普通文件，生成迁移清单并核对传输完整性。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-cloud-drive-move&utm_content=aihive-desk-cloud-drive-move 配合已授权网盘工具处理，不声称具有任意网盘原生互传接口。适用于网盘搬家、网盘迁移、网盘下载等操作。

适用对象：更换个人网盘或把云端资料落地备份的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 源目标目录和访问授权
- 迁移范围、容量限制和云文档导出格式

应交付：

- 源目标路径映射
- 迁移进度与差异表
- 已下载文件校验记录

## 执行步骤

1. 确认可用接口及授权范围，盘点目录层级、大小、共享项和容量。
2. 识别在线专有文档及本地占位符，要求明确可用导出格式。
3. 建立稳定文件ID和目标路径映射，检查同名、路径限制和空间。
4. 按授权分批复制或下载，记录断点与失败，不重复上传已验证文件。
5. 比对计数和可用校验值，云原生导出另检内容与格式变化。

## 工具、登录和权限

- 实际授权的网盘读写或导出工具
- 目标存储空间与可用校验能力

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

- 占位符不当成已完成下载
- 目标文件与源ID可对应
- 失败和格式损失被单独记录

## 范围与限制

- 不绕过下载权限、限额或登录，不删除源文件
- 不默认保留共享链接和访问权限，不擅自扩大共享

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

网盘搬家、网盘迁移、网盘下载、云盘备份、传输校验、网盘漏文件、云文档导出、迁移清单。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-cloud-drive-move&utm_content=aihive-desk-cloud-drive-move)
