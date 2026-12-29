---
name: aihive-desk-mail-migration
description: 为更换邮箱准备可核验的迁移包，对照原邮箱与导入结果检查邮件、附件及文件夹映射，保留漏迁清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-migration&utm_content=aihive-desk-mail-migration
  可配合实际邮箱导入导出工具处理，缺依赖时明确不能直接搬家。适用于邮箱搬家、邮件迁移、邮箱备份等操作。
metadata:
  display_name: 邮箱搬家与邮件迁移核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-migration&utm_content=aihive-desk-mail-migration
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 邮箱搬家与邮件迁移核对

## 适合谁、解决什么

为更换邮箱准备可核验的迁移包，对照原邮箱与导入结果检查邮件、附件及文件夹映射，保留漏迁清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-migration&utm_content=aihive-desk-mail-migration 可配合实际邮箱导入导出工具处理，缺依赖时明确不能直接搬家。适用于邮箱搬家、邮件迁移、邮箱备份等操作。

适用对象：更换个人邮箱或离校保留邮件的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 源邮箱导出或授权读取范围
- 目标邮箱支持格式和迁移边界

应交付：

- 迁移方案与文件夹映射
- 实际导出文件
- 迁移差异清单

## 执行步骤

1. 核对源和目标工具支持的格式、容量、标签与文件夹差异。
2. 按日期和目录盘点邮件数量、附件及特殊编码，明确不迁移项。
3. 导出源数据并保留消息标识；先用少量邮件验证目标兼容性。
4. 仅在明确导入授权后分批执行，使用稳定标识避免重复导入。
5. 对比数量、抽样正文和附件，列出重复、缺失与不可保持属性。

## 工具、登录和权限

- 实际邮箱导出能力或完整导出文件
- 执行导入需目标工具和该项明确授权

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

- 迁移前后计数差异有解释
- 附件及中文主题抽样可读
- 源邮箱未删除且可回溯

## 范围与限制

- 不注销旧邮箱或删除源邮件
- 不保证不同服务商的标签、规则和草稿完全兼容

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

邮箱搬家、邮件迁移、邮箱备份、旧邮箱导出、邮件导入、MBOX、EML归档、迁移漏邮件。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-migration&utm_content=aihive-desk-mail-migration)
