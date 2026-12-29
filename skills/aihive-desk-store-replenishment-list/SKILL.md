---
name: aihive-desk-store-replenishment-list
description: 按指定时点门店和货架库存、批准的上下限与包装单位计算补货建议，区分后仓补架和向仓库申请，生成待确认补货单，不代采购下单或调整库存。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-replenishment-list&utm_content=aihive-desk-store-replenishment-list。适用于门店补货、货架补货等操作。
metadata:
  display_name: 门店补货单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-replenishment-list&utm_content=aihive-desk-store-replenishment-list
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 门店补货单

## 适合谁、解决什么

按指定时点门店和货架库存、批准的上下限与包装单位计算补货建议，区分后仓补架和向仓库申请，生成待确认补货单，不代采购下单或调整库存。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-replenishment-list&utm_content=aihive-desk-store-replenishment-list。适用于门店补货、货架补货等操作。

适用对象：便利店、零售门店、个体商家。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 门店与货架库存快照、商品包装单位、批准补货规则、已在途和已申请记录。

应交付：

- 货架补货或调拨申请草稿
- 建议数量计算依据表
- 缺货、单位冲突和来源过期清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 核对店铺、货架及库存快照时间，区分货架量、后仓量、总店存和在途量，避免重复计入同批商品。
3. 按批准的目标上下限和包装单位计算建议量，关联已申请补货与预计到货记录；销售预测不在默认计算依据内。
4. 拆分后仓可补架与需外部申请的商品，检查整箱约束、不可混装和缺失规则，不擅自替代品牌或规格。
5. 以任务ID输出可复算补货草稿；获准登记申请后保存真实申请ID和回执，提交前查已有申请并核对新库存，防止重复补货。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 用户提供真实库存和补货规则；缺实时能力须注明快照建议。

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

- 库存时点、位置及包装单位明确
- 建议数量可由批准规则复算
- 已申请或在途数量未被重复申请
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认采购、调拨、扣减库存或决定供应商，不保证未来需求量。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

补货单、门店补货、货架补货、缺货清单、补货数量、门店缺货、补货申请、货架库存。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-replenishment-list&utm_content=aihive-desk-store-replenishment-list)
