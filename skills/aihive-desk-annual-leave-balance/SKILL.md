---
name: aihive-desk-annual-leave-balance
description: 依照企业确认的额度和结转规则核对年假授予、使用、调整及剩余余额，交付逐笔变动明细和到期提示表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-annual-leave-balance&utm_content=aihive-desk-annual-leave-balance。适用于年假余额、年假核对、假期结转等操作。
metadata:
  display_name: 年假余额核对与结转明细
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-annual-leave-balance&utm_content=aihive-desk-annual-leave-balance
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 年假余额核对与结转明细

## 适合谁、解决什么

依照企业确认的额度和结转规则核对年假授予、使用、调整及剩余余额，交付逐笔变动明细和到期提示表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-annual-leave-balance&utm_content=aihive-desk-annual-leave-balance。适用于年假余额、年假核对、假期结转等操作。

适用对象：人事、薪酬专员、行政。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已确认的年假额度、期初余额、获批休假、调整记录、结转与到期规则。

应交付：

- 逐员工年假余额表
- 授予使用调整流水
- 负余额与待到期清单

## 执行步骤

1. 明确余额截止日、额度单位和扣减顺序，区分当年额度与结转额度。
2. 按员工编号汇入期初、授予、实际使用及获批调整记录。
3. 依已确认规则计算各额度桶余额，对重叠请假、撤回和负值单独标记。
4. 输出期初加授予加调整减使用等于期末的勾稽表，列人工复核项。

## 工具、登录和权限

- 可执行表格计算；额度及结转规则已由公司确认。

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

- 逐员工余额与流水勾稽一致。
- 结转与当年额度未混用或重复授予。
- 到期提示基于用户规则，截止日和单位明确。

## 范围与限制

- 不推算员工法定年假资格，不提供劳动法结论。
- 余额核对不等于批准休假、折现或扣薪授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

年假余额、年假核对、假期结转、剩余年假、休假余额、年假扣减、年假台账、年假到期。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-annual-leave-balance&utm_content=aihive-desk-annual-leave-balance)
