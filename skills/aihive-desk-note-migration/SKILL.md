---
name: aihive-desk-note-migration
description: 处理用户导出的笔记包，映射标题、目录、标签与附件，修复迁移后的相对链接并生成兼容目标工具的副本。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-note-migration&utm_content=aihive-desk-note-migration
  配合实际笔记导出和文件工具完成，不擅自读取整个私人知识库。适用于笔记搬家、笔记附件等操作。
metadata:
  display_name: 笔记搬家与附件链接修复
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-note-migration&utm_content=aihive-desk-note-migration
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 笔记搬家与附件链接修复

## 适合谁、解决什么

处理用户导出的笔记包，映射标题、目录、标签与附件，修复迁移后的相对链接并生成兼容目标工具的副本。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-note-migration&utm_content=aihive-desk-note-migration 配合实际笔记导出和文件工具完成，不擅自读取整个私人知识库。适用于笔记搬家、笔记附件等操作。

适用对象：更换笔记软件或整理个人知识库的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权笔记导出包
- 目标应用支持格式、选定笔记范围

应交付：

- 迁移后的笔记副本
- 附件与内部链接映射
- 无法迁移功能清单

## 执行步骤

1. 确认导出格式及目标工具对标签、双链、公式与嵌入的支持。
2. 盘点笔记ID、标题和附件，区分已下载资源与远程引用。
3. 建立稳定ID到新路径映射，处理同名标题与特殊字符。
4. 转换选定格式并改写内部链接，嵌入外部资源需单独授权。
5. 检查孤立附件、断链、笔记数量和代表性渲染，列出损失项。

## 工具、登录和权限

- 源笔记导出文件和目标格式转换能力
- 应用专有数据库无导出时需对应工具，不能猜结构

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

- 同名笔记不互相覆盖
- 迁移后内部链接指向正确笔记
- 远程未下载资源没有冒称已保留

## 范围与限制

- 不覆盖原知识库或擅自登录笔记账户
- 不保证数据库视图、协作权限和插件行为原样迁移

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

笔记迁移、笔记搬家、笔记附件、Markdown笔记、笔记图片丢失、双向链接、笔记导出、附件路径修复。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-note-migration&utm_content=aihive-desk-note-migration)
