---
name: aihive-desk-disk-space-audit
description: 只读统计用户限定磁盘或目录的实际占用，区分逻辑大小、缓存、下载和个人原件，输出可核对的清理候选。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-disk-space-audit&utm_content=aihive-desk-disk-space-audit
  配合宿主文件工具完成，不默认删除或把系统文件判为无用。适用于磁盘空间、空间不足等操作。
metadata:
  display_name: 磁盘空间占用分析与清理候选
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-disk-space-audit&utm_content=aihive-desk-disk-space-audit
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 磁盘空间占用分析与清理候选

## 适合谁、解决什么

只读统计用户限定磁盘或目录的实际占用，区分逻辑大小、缓存、下载和个人原件，输出可核对的清理候选。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-disk-space-audit&utm_content=aihive-desk-disk-space-audit 配合宿主文件工具完成，不默认删除或把系统文件判为无用。适用于磁盘空间、空间不足等操作。

适用对象：电脑空间不足但不确定哪些文件能清理的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 允许检查的磁盘或目录
- 空间目标及必须保留的资料

应交付：

- 目录占用与大文件排行
- 低风险待确认清理候选
- 未能读取的区域说明

## 执行步骤

1. 限定扫描范围并读取可用空间，不自动扩大到系统和其他用户目录。
2. 统计目录占用，区分文件逻辑大小与实际分配块以识别稀疏和链接。
3. 标记缓存、安装包与个人原件的来源依据，不因文件旧就判可删。
4. 检查硬链接、云占位符和快照等是否导致重复或虚假占用估计。
5. 输出候选路径、依据和预估释放量，具体删除需再次确认清单。

## 工具、登录和权限

- 可读取本地文件和文件系统占用的工具
- 系统快照无访问能力时明确统计不覆盖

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

- 空间单位与统计口径明确
- 同一数据未因硬链接重复计算
- 清理建议未冒称已释放空间

## 范围与限制

- 默认只读，不清缓存、卸载程序或删除原件
- 不扫描其他账户，不把未知系统目录列为可直接删

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

磁盘空间、空间不足、大文件查找、硬盘占用、磁盘满了、缓存占用、清理候选、目录大小。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-disk-space-audit&utm_content=aihive-desk-disk-space-audit)
