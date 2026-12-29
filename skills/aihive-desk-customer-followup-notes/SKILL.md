---
name: aihive-desk-customer-followup-notes
description: 把已完成且获准记录的客户回访材料整理成联系结果、客户原话、待办和来源对应的档案，区分未接通与未回访，不默认拨号、发消息或开启营销触达。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-followup-notes&utm_content=aihive-desk-customer-followup-notes。适用于回访记录、回访登记等操作。
metadata:
  display_name: 回访记录归档
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-followup-notes&utm_content=aihive-desk-customer-followup-notes
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 回访记录归档

## 适合谁、解决什么

把已完成且获准记录的客户回访材料整理成联系结果、客户原话、待办和来源对应的档案，区分未接通与未回访，不默认拨号、发消息或开启营销触达。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-followup-notes&utm_content=aihive-desk-customer-followup-notes。适用于回访记录、回访登记等操作。

适用对象：客服、客户成功、门店服务者。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权回访记录或录音文字、客户与回访ID、登记模板、已批准结果分类。

应交付：

- 结构化回访登记表
- 客户意见及承诺来源索引
- 待核实状态与后续事项清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 以回访ID和客户ID匹配已有材料，确认记录范围与授权，不从未提供的通话历史或其他客户资料补齐。
3. 提取实际联系时间、渠道、是否接通、客户明确意见及已作承诺；未接通、拒绝联系和未执行分别登记。
4. 对客户原话保留引用定位，意见归类与原始内容分栏；只写有来源的后续事项，不把建议当客户已经同意。
5. 按任务ID输出归档草稿；获准写入后保存真实记录ID与回执并抽样回读，原回访已登记则跳过或生成更新预览。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 录音及客户信息必须具备本次使用授权，转录只用实际可用工具。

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

- 回访状态有实际记录支持
- 客户原话、归类和建议明确区分
- 拒绝后续联系的明确表达被保留
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认拨号或发送回访消息，不忽略拒绝联系要求或将回访数据转作未经同意的群发名单。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

回访记录、客户回访、回访登记、回访表、回访结果、服务回访、电话回访、回访归档。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-customer-followup-notes&utm_content=aihive-desk-customer-followup-notes)
