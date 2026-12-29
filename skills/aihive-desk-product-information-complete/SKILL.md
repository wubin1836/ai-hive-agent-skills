---
name: aihive-desk-product-information-complete
description: 从用户指定的厂家资料、说明书和已批准商品档案补齐商品信息表，逐字段保留型号、来源页码和版本，无法证实的参数列为待补，避免凭常识填规格。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-information-complete&utm_content=aihive-desk-product-information-complete。适用于参数补齐、商品补资料等操作。
metadata:
  display_name: 商品参数补齐与资料缺件检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-information-complete&utm_content=aihive-desk-product-information-complete
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 商品参数补齐与资料缺件检查

## 适合谁、解决什么

从用户指定的厂家资料、说明书和已批准商品档案补齐商品信息表，逐字段保留型号、来源页码和版本，无法证实的参数列为待补，避免凭常识填规格。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-information-complete&utm_content=aihive-desk-product-information-complete。适用于参数补齐、商品补资料等操作。

适用对象：电商运营、销售支持。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 商品主表、指定说明书或厂家页面、字段模板、可用资料版本及优先级。

应交付：

- 补齐后的商品资料草稿
- 逐字段来源与版本索引
- 未证实参数和来源冲突表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 建立型号、版本与字段矩阵，读取获准来源；网页资料需记录真实网址和读取日期，型号后缀不同不能默认通用。
3. 逐字段提取规格、材质、尺寸、包装与使用条件，保持原单位并记录换算方法，图片识别不清的数字不猜测。
4. 按用户确认来源优先级处理冲突，缺失参数保留为空和待补原因；营销描述不得代替可验证的技术规格。
5. 以任务ID交付字段差异与来源表；获准导入目标档案后保存商品ID和真实回执并回读，已有新版本冲突时暂停该项覆盖。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 来源必须为用户提供或明确允许访问的真实资料；技术字段优先采用可验证原始说明。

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

- 每个补充值有匹配型号的来源
- 单位换算和版本差异明确记录
- 缺失或冲突信息未被臆造补齐
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不生成认证、功效或兼容性结论，不把相似型号参数复制成事实。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

商品资料、参数补齐、商品补资料、产品资料整理、商品参数、规格填表、资料缺项、产品信息表。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-information-complete&utm_content=aihive-desk-product-information-complete)
