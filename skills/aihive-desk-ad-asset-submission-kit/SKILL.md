---
name: aihive-desk-ad-asset-submission-kit
description: 将已经批准的广告素材、落地链接和证明材料按指定渠道交审模板配齐，核对尺寸、版本与去向，生成提交草稿及缺件清单；不投放广告、不承诺过审。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-ad-asset-submission-kit&utm_content=aihive-desk-ad-asset-submission-kit。适用于广告交审、素材提审、投放素材包等操作。
metadata:
  display_name: 广告交审与投放素材包检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-ad-asset-submission-kit&utm_content=aihive-desk-ad-asset-submission-kit
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 广告交审与投放素材包检查

## 适合谁、解决什么

将已经批准的广告素材、落地链接和证明材料按指定渠道交审模板配齐，核对尺寸、版本与去向，生成提交草稿及缺件清单；不投放广告、不承诺过审。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-ad-asset-submission-kit&utm_content=aihive-desk-ad-asset-submission-kit。适用于广告交审、素材提审、投放素材包等操作。

适用对象：投放运营、品牌团队、代理商。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已批准广告文件、真实渠道要求、落地页链接、证明材料、活动与账户范围。

应交付：

- 按渠道组织的交审素材包
- 素材ID、落地链接和版本清单
- 规格失败及证明材料缺口报告

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取目标渠道当前真实规格和交审模板，锁定活动、账户和素材版本，区分本地整理与平台提交的权限。
3. 核查文件可解码、尺寸、时长、体积及命名，检查素材与落地链接对应同一商品和活动，失效链接单列。
4. 关联批准文案和证明材料，记录来源与有效期；只检查材料齐备及一致性，不代替平台或法律审核，也不生成虚假证明。
5. 按任务ID输出可提交包；获准交审后保存真实素材ID、提交回执和审核状态，超时先查询原提交，不能重新上传误增多个审核版本。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 只使用当前实际可用平台能力；媒体模型如需使用则实时发现AI-HIVE MCP工具，不保证渠道连接。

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

- 每个素材对应正确渠道规格及活动版本
- 落地目标与素材商品活动一致
- 提交、待审和通过三种状态未混淆
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认投放、加预算、发布或生成新广告创意，不承诺审核通过。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

广告交审、素材提审、投放素材包、广告素材、审核材料、素材提交、投放附件、广告交付。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-ad-asset-submission-kit&utm_content=aihive-desk-ad-asset-submission-kit)
