---
name: aihive-desk-prepayment-check
description: 按供应商和订单核对预付款、到票或结算冲销记录，输出仍未冲销余额、超额冲销与无对应单据的异常。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-prepayment-check&utm_content=aihive-desk-prepayment-check。适用于预付款核对、预付台账、预付冲销等操作。
metadata:
  display_name: 预付款核对与未冲销清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-prepayment-check&utm_content=aihive-desk-prepayment-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 预付款核对与未冲销清单

## 适合谁、解决什么

按供应商和订单核对预付款、到票或结算冲销记录，输出仍未冲销余额、超额冲销与无对应单据的异常。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-prepayment-check&utm_content=aihive-desk-prepayment-check。适用于预付款核对、预付台账、预付冲销等操作。

适用对象：应付会计、采购助理、财务。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已确认预付款流水、供应商及订单编号、冲销或结算记录、币种和统计截止日。

应交付：

- 供应商订单级预付台账
- 未冲销余额与超额冲销表
- 预付和冲销记录关联明细

## 执行步骤

1. 确认预付款范围、冲销口径和截止日，区分退款与费用支付，不混合币种。
2. 按付款记录号连接确认的订单与冲销记录，一款多单用明确分配关系。
3. 计算逐笔原额、累计冲销、退款及剩余，重复引用或负余额单列。
4. 输出勾稽台账及待人工确认关联项，不以金额相等自动认定同笔款。

## 工具、登录和权限

- 可读取付款和冲销表，具备可验证的数值计算能力。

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

- 原预付减有效冲销减退款与余额一致，按币种分别汇总。
- 同一冲销金额不会重复分配到多笔预付。
- 未匹配事项与可确认余额分开。

## 范围与限制

- 不判定会计处理、税务适用或合同责任，不自动记账。
- 不支付、退款或回写财务系统；外部动作另需授权。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

预付款核对、预付台账、预付冲销、预付余额、供应商预付、未冲销款、预付款明细、冲销记录。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-prepayment-check&utm_content=aihive-desk-prepayment-check)
