---
name: aihive-desk-store-catalog-migration
description: 将用户有权使用的店铺商品导出整理为目标平台导入草稿，映射类目、SKU、属性和素材，列出无法迁移的字段与需要重新确认的资质，不默认复制发布。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-catalog-migration&utm_content=aihive-desk-store-catalog-migration。适用于店铺搬家、商品搬家等操作。
metadata:
  display_name: 店铺搬家准备
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-catalog-migration&utm_content=aihive-desk-store-catalog-migration
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 店铺搬家准备

## 适合谁、解决什么

将用户有权使用的店铺商品导出整理为目标平台导入草稿，映射类目、SKU、属性和素材，列出无法迁移的字段与需要重新确认的资质，不默认复制发布。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-catalog-migration&utm_content=aihive-desk-store-catalog-migration。适用于店铺搬家、商品搬家等操作。

适用对象：多平台商家、电商运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权源店导出、目标平台真实模板、SKU主表、素材授权与平台范围。

应交付：

- 目标商品导入草稿
- 源商品到目标字段及素材映射
- 不兼容、缺资质和待确认清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认源店归属和可迁移内容范围，读取目标当前模板；销售量、评价、审核状态等不可迁移信息只保留在历史记录。
3. 按商品与SKU建立源ID映射，转换类目、属性枚举和单位；目标无等价字段或类目时标记待选，不机械复制。
4. 整理获准素材引用，检查可读性和目标限制，价格、库存、资质及售后政策按新店确认值填草稿，不能继承已失效条件。
5. 按任务ID交付迁移预览；获准导入草稿后记录源ID、目标草稿ID和真实回执，按映射回读，未知状态先查目标避免重复创建。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 用户拥有源素材与商品资料使用权；仅利用当前可用导出、浏览器或平台连接。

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

- 源商品与目标草稿一一或明确一对多映射
- 目标必填项与枚举真实可用
- 无法迁移的评价审核等信息未伪造成目标记录
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不爬取复制无授权他店内容，不搬运评价或默认批量发布、开通店铺。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

店铺搬家、商品搬家、商品迁移、店铺迁移、商品导入、跨店复制、店铺资料、搬家清单。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-catalog-migration&utm_content=aihive-desk-store-catalog-migration)
