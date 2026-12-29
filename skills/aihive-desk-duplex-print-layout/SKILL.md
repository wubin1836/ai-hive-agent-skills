---
name: aihive-desk-duplex-print-layout
description: 按纸张、装订与打印机翻边方式生成可验证的双面或小册子打印副本，说明空白页和手动回纸顺序。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-duplex-print-layout&utm_content=aihive-desk-duplex-print-layout
  配合PDF排版渲染工具完成，重点是打印拼版验收，不是普通PDF删页换序。适用于双面打印、打印页序等操作。
metadata:
  display_name: 双面打印排版与小册子页序检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-duplex-print-layout&utm_content=aihive-desk-duplex-print-layout
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 双面打印排版与小册子页序检查

## 适合谁、解决什么

按纸张、装订与打印机翻边方式生成可验证的双面或小册子打印副本，说明空白页和手动回纸顺序。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-duplex-print-layout&utm_content=aihive-desk-duplex-print-layout 配合PDF排版渲染工具完成，重点是打印拼版验收，不是普通PDF删页换序。适用于双面打印、打印页序等操作。

适用对象：需要在家打印讲义、手册或办事材料的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 待打印文档PDF
- 纸张、装订方式、打印机双面与回纸方向

应交付：

- 打印用拼版副本
- 正反面页序与折叠对照
- 两张纸试印说明

## 执行步骤

1. 确认普通双面还是折叠小册子，以及纸张、装订边和打印机翻转方式。
2. 计算物理纸张与逻辑页映射，小册子按四页倍数明确补白页。
3. 生成保留原件的拼版副本，设置页边距、缩放与装订留白。
4. 渲染正反面并模拟翻页或折叠，核对首页、末页和中缝顺序。
5. 提供小批试印步骤；未知回纸方向要求先用编号纸验证。

## 工具、登录和权限

- 真实PDF拼版与渲染工具
- 实际打印需要打印机控制能力及用户明确打印授权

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

- 逻辑页全部出现且不重复漏页
- 正反方向与装订方式匹配
- 补白页和缩放比例明确

## 范围与限制

- 不默认发送打印任务或消耗纸墨
- 不知道打印机回纸机制时不猜固定手动进纸方向

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

双面打印、小册子打印、打印页序、长边翻转、短边翻转、手动双面、骑马订排版、打印留白。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-duplex-print-layout&utm_content=aihive-desk-duplex-print-layout)
