---
name: aihive-desk-menu-version-sync
description: 以批准菜品主表为基准核对堂食、外卖和打印菜单版本，生成名称、规格、可售状态及价格的逐渠道更新草稿，防止漏改和串版本，不默认改价发布。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-menu-version-sync&utm_content=aihive-desk-menu-version-sync。适用于菜单更新、菜单同步、菜单改价等操作。
metadata:
  display_name: 菜单同步更新
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-menu-version-sync&utm_content=aihive-desk-menu-version-sync
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 菜单同步更新

## 适合谁、解决什么

以批准菜品主表为基准核对堂食、外卖和打印菜单版本，生成名称、规格、可售状态及价格的逐渠道更新草稿，防止漏改和串版本，不默认改价发布。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-menu-version-sync&utm_content=aihive-desk-menu-version-sync。适用于菜单更新、菜单同步、菜单改价等操作。

适用对象：餐饮门店、小吃商家、连锁运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准菜品主表、指定菜单文件或页面、渠道差异规则、生效时间和修改范围。

应交付：

- 菜品到各渠道字段的更新草稿
- 菜单版本差异与遗漏清单
- 更新批次及生效检查表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认批准主表和各渠道允许差异，建立菜品ID与规格映射；堂食与外卖同名不同份量不能视为同一价目。
3. 读取指定菜单版本，比较名称、规格、批准价格、售卖状态及有效时间，保留原值、拟值和来源。
4. 检查渠道选项、加料组合和售罄状态是否依赖父菜品，区分临时售罄与长期下架，不自动修改未授权依赖项。
5. 按任务ID交付更新预览；授权保存后记录渠道菜品ID与真实回执并回读，改价生效、发布或实际打印单独确认，异常先查当前版本。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 菜品主表必须包含稳定ID或经确认映射；只操作当前可访问渠道。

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

- 同名不同规格的菜品未错误合并
- 每项价格修改均匹配批准渠道与时间
- 未授权菜单和依赖项保持不变
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认改价、下架、发布或打印，不编造过敏原和菜品配料。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

菜单更新、菜单同步、菜单改价、菜品漏改、外卖菜单、门店菜单、菜单版本、菜品资料。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-menu-version-sync&utm_content=aihive-desk-menu-version-sync)
