---
name: aihive-desk-asset-stocktake
description: 核对固定资产台账与现场盘点表，按资产编号输出未盘到、多盘到、位置不符和责任人差异，形成可复核盘点结果。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-stocktake&utm_content=aihive-desk-asset-stocktake。适用于账实核对等操作。
metadata:
  display_name: 固定资产盘点与账实核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-stocktake&utm_content=aihive-desk-asset-stocktake
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 固定资产盘点与账实核对

## 适合谁、解决什么

核对固定资产台账与现场盘点表，按资产编号输出未盘到、多盘到、位置不符和责任人差异，形成可复核盘点结果。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-stocktake&utm_content=aihive-desk-asset-stocktake。适用于账实核对等操作。

适用对象：行政、资产管理员、财务。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 资产台账、盘点记录、资产编码规则、盘点基准日及确认过的调拨记录。

应交付：

- 账实差异明细
- 按地点和责任人汇总的盘点表
- 重复编号与待查资产清单

## 执行步骤

1. 固定盘点基准日和资产粒度，资产编号保留前导零，序列号与名称分别记录。
2. 按资产编号关联盘点表，重复扫码和无编号记录隔离处理。
3. 结合基准日前有效调拨比对位置、责任人及数量，盘点未覆盖区域单列。
4. 输出未盘到、多盘到和字段差异，保留现场记录来源供复查。

## 工具、登录和权限

- 具备可读取的台账和盘点记录，不假定接入扫码硬件。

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

- 台账资产数与已匹配、未盘到和异常键数量勾稽。
- 未覆盖区域不直接认定盘亏。
- 名称相似但编号不同的资产不自动归并。

## 范围与限制

- 不确认资产灭失、自动报废或作会计调整。
- 照片和表格核对不能代替现场盘点；回写需具体授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

资产盘点、账实核对、盘点差异、固定资产、资产编号、盘盈盘亏、设备盘点、资产台账。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-stocktake&utm_content=aihive-desk-asset-stocktake)
