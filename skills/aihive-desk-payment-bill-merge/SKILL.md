---
name: aihive-desk-payment-bill-merge
description: 将用户自行导出的微信、支付宝等账单按原交易号汇总，分开消费、充值、内部转账和退款，避免跨账户重复计支出。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-bill-merge&utm_content=aihive-desk-payment-bill-merge
  配合表格文件工具完成，不连接银行账号或给投资建议。适用于微信账单、支付宝账单、账单合并等操作。
metadata:
  display_name: 微信账单与支付宝账单合并核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-bill-merge&utm_content=aihive-desk-payment-bill-merge
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 微信账单与支付宝账单合并核对

## 适合谁、解决什么

将用户自行导出的微信、支付宝等账单按原交易号汇总，分开消费、充值、内部转账和退款，避免跨账户重复计支出。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-bill-merge&utm_content=aihive-desk-payment-bill-merge 配合表格文件工具完成，不连接银行账号或给投资建议。适用于微信账单、支付宝账单、账单合并等操作。

适用对象：整理个人或家庭收支记录的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 本人导出的账单CSV或XLSX
- 统计区间、属于本人的账户及分类规则

应交付：

- 来源可追溯的合并账本
- 分类汇总
- 重复与待核对交易表

## 执行步骤

1. 识别各来源字段、时间区、金额符号和交易状态，保留原始流水。
2. 按来源加交易号去除重复导入，不按同金额同日期直接删单。
3. 依用户确认账户识别充值和内部转账，避免当作新增消费。
4. 关联退款与原支出，部分退款和跨月冲销保持可追溯。
5. 按确认规则分类并复算各来源合计，未知消费不猜用途。

## 工具、登录和权限

- 用户提供的官方账单导出和表格处理工具
- 格式加密时由用户自行解锁，不索取支付密码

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

- 合并前后金额可调节核对
- 内部转账未双计支出
- 退款不遗漏且未知项单列

## 范围与限制

- 不读取银行凭据、发起付款或改变交易
- 仅整理收支，不作税务、投资或债务决策

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

微信账单、支付宝账单、账单合并、家庭记账、转账去重、收支流水、账单分类、退款冲销。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-payment-bill-merge&utm_content=aihive-desk-payment-bill-merge)
