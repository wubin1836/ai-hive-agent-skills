---
name: aihive-desk-support-faq-import
description: 把现有政策、产品说明和人工确认答案整理为目标客服系统可导入的问答文件，保留适用条件、有效期与来源，检查重复问题和冲突答案。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-faq-import&utm_content=aihive-desk-support-faq-import。适用于客服问答、FAQ导入、话术导入等操作。
metadata:
  display_name: 客服问答导入
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-faq-import&utm_content=aihive-desk-support-faq-import
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 客服问答导入

## 适合谁、解决什么

把现有政策、产品说明和人工确认答案整理为目标客服系统可导入的问答文件，保留适用条件、有效期与来源，检查重复问题和冲突答案。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-faq-import&utm_content=aihive-desk-support-faq-import。适用于客服问答、FAQ导入、话术导入等操作。

适用对象：客服主管、网店商家、服务团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权政策与说明、已有问答、目标系统导入模板、适用店铺与版本。

应交付：

- 匹配目标字段的问答导入草稿
- 答案来源及生效条件表
- 重复冲突与待审批问题表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取真实导入模板，确认必填字段、分类层级、编码、长度和批次限制；以一条问答验证本地解析，不猜目标系统字段。
3. 按用户实际提问归并同义问，保留型号、地区、时效等前提；只从指定政策提取答案，无法证实的问题留待人工处理。
4. 检查同问异答、过期政策与循环转接，设置适用范围、人工升级条件和来源定位；在副本中生成导入草稿。
5. 默认交付预览与冲突报告；获准导入后分批记录任务ID、知识条目ID和真实回执，抽样回读内容，超时先查原批次。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 目标平台模板或可访问字段说明；只使用当前账号确实可用的导入能力。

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

- 每个答案均有来源与适用条件
- 必填字段、长度及编码通过模板检查
- 冲突答案未混入可导入批次
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不把生成的回答当已批准政策，不默认启用自动回复或覆盖线上知识库。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

客服问答、FAQ导入、话术导入、客服知识库、问答模板、标准答案、机器人问答、知识库导入。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-support-faq-import&utm_content=aihive-desk-support-faq-import)
