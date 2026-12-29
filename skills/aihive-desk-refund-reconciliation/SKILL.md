---
name: aihive-desk-refund-reconciliation
description: 将真实售后记录与支付账单中的退款逐单对应，分清申请中、商家已处理和资金已到账，输出金额差异及待核对清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-refund-reconciliation&utm_content=aihive-desk-refund-reconciliation
  配合文件工具完成，不代用户申请退款或联系商家。适用于退款到账、退款核对等操作。
metadata:
  display_name: 网购退款到账核对与未回款清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-refund-reconciliation&utm_content=aihive-desk-refund-reconciliation
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 网购退款到账核对与未回款清单

## 适合谁、解决什么

将真实售后记录与支付账单中的退款逐单对应，分清申请中、商家已处理和资金已到账，输出金额差异及待核对清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-refund-reconciliation&utm_content=aihive-desk-refund-reconciliation 配合文件工具完成，不代用户申请退款或联系商家。适用于退款到账、退款核对等操作。

适用对象：退货较多、需要核查到账的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 订单与售后记录
- 对应支付账户导出账单、统计截止日

应交付：

- 订单到退款流水匹配表
- 未匹配及金额差异表

## 执行步骤

1. 读取订单号、售后号、退款金额与状态，保留实际截图或文件来源。
2. 按交易号及原订单关联退款流水，同金额不作为唯一匹配条件。
3. 区分退款申请、平台成功和账户入账三个时间点。
4. 处理部分退款、拆单、运费及多渠道退回，无法确定的单列。
5. 以明确截止日汇总已到账、等待和疑似差额，不猜未来到账日。

## 工具、登录和权限

- 实际订单、售后和支付账单导出
- 识别截图需实际OCR或用户补全交易字段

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

- 申请成功不等于资金到账
- 部分退款累计与原单金额合理
- 每笔到账均能追到真实流水

## 范围与限制

- 不代申请退款、发起争议或发送催款
- 不接入支付密码，不作金融纠纷责任判断

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

退款到账、退货退款、退款核对、未到账退款、退款流水、部分退款、原路退回、网购售后。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-refund-reconciliation&utm_content=aihive-desk-refund-reconciliation)
