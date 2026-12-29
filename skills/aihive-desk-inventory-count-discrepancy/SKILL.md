---
name: aihive-desk-inventory-count-discrepancy
description: 对照盘点表、指定时点库存账和已知出入库记录定位漏盘、重复盘点、单位错位及待复核差异，保留差异解释依据，不自动调账或认定损耗责任。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-inventory-count-discrepancy&utm_content=aihive-desk-inventory-count-discrepancy。适用于实盘差异、盘点漏项等操作。
metadata:
  display_name: 商品实盘差异与盘点漏项核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-inventory-count-discrepancy&utm_content=aihive-desk-inventory-count-discrepancy
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 商品实盘差异与盘点漏项核对

## 适合谁、解决什么

对照盘点表、指定时点库存账和已知出入库记录定位漏盘、重复盘点、单位错位及待复核差异，保留差异解释依据，不自动调账或认定损耗责任。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-inventory-count-discrepancy&utm_content=aihive-desk-inventory-count-discrepancy。适用于实盘差异、盘点漏项等操作。

适用对象：门店店主、仓管、运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权盘点表、库存快照与截止时点、商品单位、截止前后出入库记录。

应交付：

- SKU与库位的盘点差异表
- 可能解释及来源记录
- 需要实物复盘的清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认盘点截止时点、库位范围与库存口径，将整箱、散件及组合装统一到明确基础单位，原计量值完整保留。
3. 按SKU和库位匹配账面与实盘，识别重复盘点、漏盘、错位和未知SKU，同名商品不得直接合并。
4. 核对截止前后真实出入库记录，区分时间差、单位差和未解释差异；只有得到证据的解释才能标为已核实。
5. 按任务ID交付差异与复盘建议；获准更新盘点台账后保存真实记录ID和回执，库存调整需另行批准且先核对最新账面，避免重复调整。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 真实盘点及账面来源可读；没有实时台账只能提供历史快照核对。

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

- 差异基于同一时点与单位口径
- 已解释差异有真实出入库或复盘来源
- 未知原因没有被直接归因到人员或损耗
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认库存调账、不认定盗损责任、不作财务入账或损益结论。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

盘点差异、实盘差异、盘点漏项、盘点表核对、库存不符、盘点错数、复盘清单、盘盈盘亏。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-inventory-count-discrepancy&utm_content=aihive-desk-inventory-count-discrepancy)
