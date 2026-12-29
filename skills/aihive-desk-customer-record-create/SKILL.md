---
name: aihive-desk-customer-record-create
description: 从用户授权的名片、咨询表和沟通资料整理客户档案，核对公司、联系人、需求及来源，处理重复记录和缺字段，生成目标CRM可用的导入草稿。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-record-create&utm_content=aihive-desk-customer-record-create。适用于客户建档、客户录入等操作。
metadata:
  display_name: 客户建档
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-record-create&utm_content=aihive-desk-customer-record-create
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 客户建档

## 适合谁、解决什么

从用户授权的名片、咨询表和沟通资料整理客户档案，核对公司、联系人、需求及来源，处理重复记录和缺字段，生成目标CRM可用的导入草稿。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-record-create&utm_content=aihive-desk-customer-record-create。适用于客户建档、客户录入等操作。

适用对象：销售、个体服务商、小团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权客户材料、已有客户清单、目标CRM字段模板、允许收集的字段与用途。

应交付：

- 客户档案导入草稿
- 重复候选与字段冲突表
- 来源、授权范围及缺失字段记录

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取目标字段模板与已有客户ID，按个人联系人和企业账户分层映射，不把公司同名或姓名相同直接视为同一客户。
3. 从获准材料提取明确提供的业务联系方式、需求和沟通来源，标注识别不确定项；不推断年龄、收入等未提供属性。
4. 按可靠客户ID或明确联系方式寻找重复候选，保留多个联系人归属及字段冲突，只对有证据的记录合并草稿。
5. 按任务ID生成新增与更新预览；授权导入后保存真实客户ID、批次回执并回读，状态未知先查询，不重复建立客户。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅处理用户有权使用的客户资料；CRM可用性以当前宿主实际连接为准。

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

- 公司、联系人及业务关系没有错误合并
- 敏感或未授权字段未进入导入表
- 新增与更新分别列出并可回到来源
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不搜集未授权个人信息，不默认营销触达、群发、分级或判定客户信用。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

客户建档、客户录入、客户资料、客户档案、联系人录入、客户卡片、CRM导入、客户信息表。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-record-create&utm_content=aihive-desk-customer-record-create)
