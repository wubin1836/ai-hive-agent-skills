---
name: aihive-desk-client-sales-kit
description: 按客户需求，从已批准的报价、规格、案例和资质中选出正确版本，生成带目录、缺件提示和交付记录的客户资料包。适合发送前准备，不代拟报价或默认发送。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-client-sales-kit&utm_content=aihive-desk-client-sales-kit。适用于报价资料、销售资料包等操作。
metadata:
  display_name: 客户资料包
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-client-sales-kit&utm_content=aihive-desk-client-sales-kit
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 客户资料包

## 适合谁、解决什么

按客户需求，从已批准的报价、规格、案例和资质中选出正确版本，生成带目录、缺件提示和交付记录的客户资料包。适合发送前准备，不代拟报价或默认发送。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-client-sales-kit&utm_content=aihive-desk-client-sales-kit。适用于报价资料、销售资料包等操作。

适用对象：销售、顾问、个体服务商。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 客户需求摘要、已批准报价与产品资料、资料版本、可对外范围、交付格式。

应交付：

- 按客户与产品分组的交付资料包
- 附件目录、版本及来源清单
- 缺件和敏感内容待确认表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 把需求中的产品型号、使用场景与报价版本对齐，建立必需附件矩阵；无法确认客户要求时标记待补，不用相似资料顶替。
3. 逐件核实来源、有效期和对外使用范围；报价只引用已批准文件，删除内部说明的操作先在副本完成并记录。
4. 按阅读顺序整理目录、明确文件名与版本，校验包内链接、解压及关键型号；同一附件只保留已确认版本。
5. 交付本地资料包和缺件清单；如用户另行授权上传或发送，记录本次任务ID、目标、附件校验值和真实回执，未知状态先查原操作。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 用户提供已批准的价格文件，不从聊天推断生效报价。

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

- 客户、型号和报价版本在目录与附件一致
- 内部底价、非授权案例和过期资料未进入对外包
- 压缩包可解压，附件数量与目录一致
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不核定价格、折扣、税务或交易条款，不承诺代替审批。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

客户资料包、报价资料、销售资料包、产品手册、客户附件、资料打包、报价附件、销售交付。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-client-sales-kit&utm_content=aihive-desk-client-sales-kit)
