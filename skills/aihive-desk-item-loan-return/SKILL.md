---
name: aihive-desk-item-loan-return
description: 把设备、工卡和办公物品的领用、归还与转借记录对齐，列出在借余额、逾期及无对应领用记录的归还项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-item-loan-return&utm_content=aihive-desk-item-loan-return。适用于物品领还、借用归还、领用台账等操作。
metadata:
  display_name: 物品领用台账与借用归还核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-item-loan-return&utm_content=aihive-desk-item-loan-return
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 物品领用台账与借用归还核对

## 适合谁、解决什么

把设备、工卡和办公物品的领用、归还与转借记录对齐，列出在借余额、逾期及无对应领用记录的归还项。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-item-loan-return&utm_content=aihive-desk-item-loan-return。适用于物品领还、借用归还、领用台账等操作。

适用对象：行政、库房管理员、设备管理员。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 领用和归还记录、物品编号、借用单号、约定归还日、转借或报损确认记录。

应交付：

- 物品在借与库存变动台账
- 到期和逾期归还表
- 无法匹配及数量差异清单

## 执行步骤

1. 区分按件编号与按数量管理的物品，确认借用单号和数量单位。
2. 按单号、物品与领用人匹配归还，部分归还保留剩余量，转借保存链路。
3. 以指定基准日计算逾期，对无归还日、超额归还或负库存单列。
4. 输出个人在借清单及来源流水，催还内容仅形成草稿。

## 工具、登录和权限

- 可读取领用、归还和物品基础资料。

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

- 期初在借加领用减归还与期末在借一致。
- 同一归还记录不重复抵扣多个借用单。
- 逾期只基于明确约定归还日，不自行设期限。

## 范围与限制

- 不自动扣款、认定责任或发送催还消息。
- 物品状态不清时不把台账余额当作实际遗失。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

物品领还、借用归还、领用台账、设备借用、逾期归还、领用登记、借还核对、归还清单。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-item-loan-return&utm_content=aihive-desk-item-loan-return)
