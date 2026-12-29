---
name: aihive-desk-publication-receipt-archive
description: 核对用户已有发布计划与真实文章、视频或帖子链接，整理账号、内容ID、发布时间和可见状态，识别漏发、错账号及重复记录，不把提交或排队当成已发布。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-publication-receipt-archive&utm_content=aihive-desk-publication-receipt-archive。适用于发布回执、发布记录、发帖核对等操作。
metadata:
  display_name: 发布回执归档
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-publication-receipt-archive&utm_content=aihive-desk-publication-receipt-archive
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 发布回执归档

## 适合谁、解决什么

核对用户已有发布计划与真实文章、视频或帖子链接，整理账号、内容ID、发布时间和可见状态，识别漏发、错账号及重复记录，不把提交或排队当成已发布。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-publication-receipt-archive&utm_content=aihive-desk-publication-receipt-archive。适用于发布回执、发布记录、发帖核对等操作。

适用对象：内容运营、品牌团队、代理商。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定发布计划、已提供发布链接或回执、允许核对的账号、素材版本映射。

应交付：

- 计划到真实内容ID的发布核对表
- 发布时间和可见状态来源记录
- 漏项、错号及未验证清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 将计划条目、预期账号与素材版本建立唯一映射，仅访问用户指定的发布结果，不替用户创建新帖子。
3. 读取真实链接或平台回执，核对最终账号、内容ID、发布时间及可见状态，区分草稿、排队、审核中、已发和删除。
4. 比对标题或素材关键特征确认版本，识别同一内容多次登记和计划漏项；有登录限制时标注未验证而非认定未发布。
5. 按任务ID交付归档台账；获准回写发布记录后保存真实行ID及回执，重复运行按平台内容ID去重，补发或删除必须另行授权。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 平台可见性取决于真实可用读取能力；不通过绕过登录或隐私设置验证。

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

- 已发布状态有真实可核实链接或回执
- 账号及素材版本对应计划
- 未验证、未发布与已删除没有混淆
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认发帖、补发、删帖或群发，不把归档动作等同于主内容已发布。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

发布回执、发布记录、发帖核对、内容已发布、发布漏项、链接归档、上线验收、发布台账。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-publication-receipt-archive&utm_content=aihive-desk-publication-receipt-archive)
