---
name: aihive-desk-parcel-register
description: 核对寄收件、运单和内部领件记录，整理未领取、运单重复及月结费用差异，输出可追踪的快递台账。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-parcel-register&utm_content=aihive-desk-parcel-register。适用于快递签收、寄件登记等操作。
metadata:
  display_name: 快递台账整理与签收核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-parcel-register&utm_content=aihive-desk-parcel-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 快递台账整理与签收核对

## 适合谁、解决什么

核对寄收件、运单和内部领件记录，整理未领取、运单重复及月结费用差异，输出可追踪的快递台账。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-parcel-register&utm_content=aihive-desk-parcel-register。适用于快递签收、寄件登记等操作。

适用对象：前台、行政、仓管。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 收寄件登记、内部签领表、授权运单状态导出和月结账单（如需），统计截止日。

应交付：

- 收寄件及内部领件台账
- 未领取与运单异常清单
- 月结费用差异明细

## 执行步骤

1. 统一运单号和件数，保留前导零并区别主单、子单与内部登记编号。
2. 关联物流签收与内部领件，二者分栏，快递员签收不等于员工领取。
3. 按已提供账单比对运单、计费金额与重复收费候选，未提供状态不伪造查询。
4. 输出异常及按部门汇总表，电话地址仅在必要受控记录中保留。

## 工具、登录和权限

- 可读取登记和账单；实时查物流需实际可用且获准的渠道。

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

- 物流签收和内部领件不混为一类完成状态。
- 重复运单不重复计算件数或费用。
- 费用差异可回查账单行，未知物流状态有标记。

## 范围与限制

- 不自动联系收件人、投诉、申请赔付或追踪无关个人包裹。
- 默认遮蔽私人电话、地址和私人包裹内容。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

快递台账、快递签收、寄件登记、运单核对、领件登记、未领快递、快递费用、快递月结。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-parcel-register&utm_content=aihive-desk-parcel-register)
