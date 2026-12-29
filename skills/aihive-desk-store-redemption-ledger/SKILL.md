---
name: aihive-desk-store-redemption-ledger
description: 把真实核销导出、到店记录和订单清单对应起来，区分已核销、待核实和重复记录，生成服务登记差异表；不凭截图代替平台核销，也不默认执行核销。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-redemption-ledger&utm_content=aihive-desk-store-redemption-ledger。适用于核销记录、到店核销、核销表等操作。
metadata:
  display_name: 到店核销整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-redemption-ledger&utm_content=aihive-desk-store-redemption-ledger
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 到店核销整理

## 适合谁、解决什么

把真实核销导出、到店记录和订单清单对应起来，区分已核销、待核实和重复记录，生成服务登记差异表；不凭截图代替平台核销，也不默认执行核销。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-redemption-ledger&utm_content=aihive-desk-store-redemption-ledger。适用于核销记录、到店核销、核销表等操作。

适用对象：团购门店、活动执行、工作室。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权核销导出、订单与到店记录、服务项目清单、核销时点与唯一键。

应交付：

- 订单到服务及真实核销记录对照表
- 漏记、重复和状态冲突清单
- 待核实服务登记草稿

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取平台核销记录及导出时点，优先使用核销流水ID关联订单；兑换码和客户联系方式按最小必要原则遮挡展示。
3. 对应到店时间与实际服务记录，区分一次核销多项服务、分次使用和仅到店未核销，不把签到视为已消费。
4. 核查同流水重复导出、同券多次记录和已撤销核销，冲突仅列待核实，不擅自补核或撤销。
5. 按任务ID输出登记差异；获准回写本地服务台账后保存真实行ID与回执，重复运行按核销流水跳过；任何平台核销动作另需明确授权。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需可验证核销来源；仅截图时注明不能确认平台最新状态。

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

- 已核销状态来自真实核销流水
- 签到、出示券码与消费核销未混淆
- 重复导出不重复计次且撤销记录保留
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认核销、撤销、退款或改变订单权益，不对券码有效性作无来源保证。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

核销记录、到店核销、核销表、团购核销、兑换登记、核销对照、核销漏记、重复核销。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-redemption-ledger&utm_content=aihive-desk-store-redemption-ledger)
