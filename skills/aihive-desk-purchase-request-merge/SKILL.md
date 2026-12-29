---
name: aihive-desk-purchase-request-merge
description: 汇集各部门请购表，按确认的物料规格合并数量，保留需求来源、交付时间和成本归属，单列不能合并的差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-purchase-request-merge&utm_content=aihive-desk-purchase-request-merge。适用于需求合单、采购合单、请购汇总等操作。
metadata:
  display_name: 采购需求合单与规格差异检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-purchase-request-merge&utm_content=aihive-desk-purchase-request-merge
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 采购需求合单与规格差异检查

## 适合谁、解决什么

汇集各部门请购表，按确认的物料规格合并数量，保留需求来源、交付时间和成本归属，单列不能合并的差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-purchase-request-merge&utm_content=aihive-desk-purchase-request-merge。适用于需求合单、采购合单、请购汇总等操作。

适用对象：采购专员、行政、各部门采购接口人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 部门请购表、物料编码或规格标准、需求日期、已批准范围、单位换算和成本归属。

应交付：

- 按同规格归并的采购需求表
- 合并行到原请购行映射
- 规格冲突与重复申请候选

## 执行步骤

1. 固定本轮已批准需求范围，以原请购单号和行号建立稳定来源键。
2. 规范物料编码、规格和单位，仅使用已确认别名与换算，不按名称相近直接并单。
3. 按可合并规格和交期分组求和，保留各部门分配及不可替代要求。
4. 检查重复请购候选和合并总量，输出待采购确认清单而不生成采购承诺。

## 工具、登录和权限

- 可读取多份表格并进行确定性分组求和。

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

- 合并数量可按来源行展开复算，单位一致。
- 交付日或关键规格不同不隐去差异。
- 疑似重复仅标记，不未经确认扣掉真实需求。

## 范围与限制

- 不批准请购、选定替代品或自动下单；金额估算需明确单价来源。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

需求合单、采购合单、请购汇总、采购需求、物料规格、部门请购、重复请购、需求汇总。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-purchase-request-merge&utm_content=aihive-desk-purchase-request-merge)
