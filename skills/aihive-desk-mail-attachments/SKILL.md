---
name: aihive-desk-mail-attachments
description: 按发件人、日期和主题筛选邮件，批量保存真实附件并登记来源，识别同名文件和下载失败项。适合集中领取材料，不代替邮件全文备份。可在极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-attachments&utm_content=aihive-desk-mail-attachments
  配合宿主已授权邮箱工具执行。适用于邮件附件、附件下载、批量下载等操作。
metadata:
  display_name: 邮件附件批量下载与来源登记
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-attachments&utm_content=aihive-desk-mail-attachments
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 邮件附件批量下载与来源登记

## 适合谁、解决什么

按发件人、日期和主题筛选邮件，批量保存真实附件并登记来源，识别同名文件和下载失败项。适合集中领取材料，不代替邮件全文备份。可在极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-attachments&utm_content=aihive-desk-mail-attachments 配合宿主已授权邮箱工具执行。适用于邮件附件、附件下载、批量下载等操作。

适用对象：需要收集学校、房东或服务商材料的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获准邮箱或EML文件
- 筛选条件、目标目录

应交付：

- 已下载附件目录
- 邮件到附件映射表
- 失败和待确认列表

## 执行步骤

1. 确认邮箱范围、日期和是否包含内嵌图片，仅列符合条件的邮件。
2. 读取真实附件元数据，区分普通附件、内嵌图片及云盘链接。
3. 按消息ID和附件ID生成稳定标识，检测同名碰撞后保存副本。
4. 记录发件时间、来源邮件、大小和校验值，失败项独立重试。
5. 核对符合条件附件数与成功、跳过、失败总数，交付目录。

## 工具、登录和权限

- 已授权邮箱读取接口或邮件导出文件
- 本地文件写入能力；缺邮箱工具时要求导出材料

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

- 每个文件均能对应原邮件
- 同名附件无静默覆盖
- 下载结果可打开且计数守恒

## 范围与限制

- 不发送、删除或标记原邮件
- 不自动打开可执行附件，不上传无关邮件内容

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

邮件附件、附件下载、批量下载附件、邮箱附件、下载发票附件、附件漏下载、同名附件、附件来源。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-attachments&utm_content=aihive-desk-mail-attachments)
