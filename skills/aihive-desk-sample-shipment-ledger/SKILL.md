---
name: aihive-desk-sample-shipment-ledger
description: 把已批准的样品申请、SKU、收件授权、物流和回收要求整理成寄样台账，区分待寄、已寄、签收与未确认，提供按来源核实的缺件及重复申请清单。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sample-shipment-ledger&utm_content=aihive-desk-sample-shipment-ledger。适用于寄样登记、样品跟进等操作。
metadata:
  display_name: 寄样台账整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sample-shipment-ledger&utm_content=aihive-desk-sample-shipment-ledger
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 寄样台账整理

## 适合谁、解决什么

把已批准的样品申请、SKU、收件授权、物流和回收要求整理成寄样台账，区分待寄、已寄、签收与未确认，提供按来源核实的缺件及重复申请清单。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sample-shipment-ledger&utm_content=aihive-desk-sample-shipment-ledger。适用于寄样登记、样品跟进等操作。

适用对象：品牌运营、销售、达人合作团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已批准样品申请、SKU清单、收件授权、已有寄样与物流记录、回收约定。

应交付：

- 样品寄送与回收台账
- 重复申请和缺少信息清单
- 按样品批次的交接记录

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按申请ID、合作对象和样品SKU建立记录，核对审批状态、数量与可寄地区；收件信息只取获准申请。
3. 关联仓库和物流记录，区分申请、实际寄出、签收、退回和回收；不得把寄样意向或物流截图当实际出库回执。
4. 检查同一合作对象重复申请、同款多次寄样和遗漏回收约定，保留原因及负责人的现有记录，不自动审批追加样品。
5. 按任务ID输出待办批次；若用户批准台账回写，保存申请行ID和真实回执并抽样回读，重复执行依据申请ID跳过已完成项。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需要用户指定的申请及物流来源，不自动搜集合作对象私人联系方式。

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

- 每件样品对应申请、SKU与数量
- 寄出和签收状态有真实物流或仓库来源
- 重复申请与回收未确认项独立列出
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不下单寄件、不批准赠品、不联系达人或代签收，不推定内容合作已经达成。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

寄样台账、寄样登记、样品跟进、达人寄样、样品清单、寄样单、样品签收、样品回收。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sample-shipment-ledger&utm_content=aihive-desk-sample-shipment-ledger)
