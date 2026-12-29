---
name: aihive-desk-utility-meter-ledger
description: 整理用户提供的水电燃气账单和表读数，核对期间、用量、计价口径与重复收费候选，输出来源可追溯的台账。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-utility-meter-ledger&utm_content=aihive-desk-utility-meter-ledger
  配合表格和识别工具执行，不诊断设备故障或直接向服务商争议。适用于水电账单、抄表记录等操作。
metadata:
  display_name: 水电燃气账单与抄表记录核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-utility-meter-ledger&utm_content=aihive-desk-utility-meter-ledger
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 水电燃气账单与抄表记录核对

## 适合谁、解决什么

整理用户提供的水电燃气账单和表读数，核对期间、用量、计价口径与重复收费候选，输出来源可追溯的台账。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-utility-meter-ledger&utm_content=aihive-desk-utility-meter-ledger 配合表格和识别工具执行，不诊断设备故障或直接向服务商争议。适用于水电账单、抄表记录等操作。

适用对象：核对家庭或合租房公用事业费用的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 账单、抄表照片和实际计费规则
- 户表对应关系、统计区间

应交付：

- 分表分期用量费用台账
- 差异与待核对清单

## 执行步骤

1. 按表号和户名必要标识分组，区分预付充值与实际用量账单。
2. 读取起止日期、前后读数及单位，照片识别不确定数字标待核。
3. 检查估抄、实抄、换表和累计阶梯口径，不直接套用单价。
4. 用已提供计费规则复算，附加费、税费和余额分列。
5. 输出期间重叠、读数异常及金额差异，异常仅作核查候选。

## 工具、登录和权限

- 账单解析和精确计算能力
- 抄表照片需可用OCR；计费规则未知则不推算应缴费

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

- 充值不被当作当期消费
- 换表和估抄未产生伪负用量
- 金额复算口径有来源

## 范围与限制

- 不缴费、改套餐或提交争议
- 不将异常用量直接解释为漏水、偷电或安全结论

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

水电账单、燃气账单、抄表记录、电表读数、水费核对、用量对账、估抄实抄、公共费用。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-utility-meter-ledger&utm_content=aihive-desk-utility-meter-ledger)
