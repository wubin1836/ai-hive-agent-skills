---
name: aihive-desk-repair-ticket-register
description: 把客户报修、设备序列号、附件、外观与已知故障整理为送修登记草稿，保留客户陈述和检查事实的差别，生成缺件及交接清单，不推断故障原因或自动接单承诺。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-repair-ticket-register&utm_content=aihive-desk-repair-ticket-register。适用于维修登记、维修工单、报修单等操作。
metadata:
  display_name: 维修工单登记
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-repair-ticket-register&utm_content=aihive-desk-repair-ticket-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 维修工单登记

## 适合谁、解决什么

把客户报修、设备序列号、附件、外观与已知故障整理为送修登记草稿，保留客户陈述和检查事实的差别，生成缺件及交接清单，不推断故障原因或自动接单承诺。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-repair-ticket-register&utm_content=aihive-desk-repair-ticket-register。适用于维修登记、维修工单、报修单等操作。

适用对象：维修门店、售后服务点、个体技师。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权报修材料、设备照片和序列号、随附物品、已有工单、登记模板。

应交付：

- 维修工单登记草稿
- 设备及随附物品交接清单
- 客户陈述、可见情况和待检测项表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按已有工单或设备序列号关联材料，核对品牌型号和联系方式，无法读清序列号保留待确认而非猜填。
3. 分栏记录客户描述、可见外观、已做检查和未知项，照片仅支持可见事实，不推断内部损坏、保修资格或维修价格。
4. 登记充电器等附件、锁机及数据处理限制，发现可能暴露密码的材料不写入普通台账，提示使用安全交接方式。
5. 按任务ID交付登记预览；获准创建工单后保存真实工单ID及回执并回读，按序列号和原申请查重，维修与报价承诺单独确认。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 只登记本次获准设备和客户数据；使用真实可用工单或文件能力。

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

- 序列号、型号和附件有明确来源
- 客户陈述未改写成检测结论
- 密码、访问令牌等未进入普通工单备注
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不执行维修、解锁、数据恢复或安全绕过，不默认承诺价格、工期和保修。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

维修登记、维修工单、报修单、送修登记、故障记录、维修接单、设备登记、维修进度。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-repair-ticket-register&utm_content=aihive-desk-repair-ticket-register)
