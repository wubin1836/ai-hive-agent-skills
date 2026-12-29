---
name: aihive-desk-seal-use-register
description: 把用印申请、审批与实际盖章登记对应起来，按文件和印章类别列份数、缺批准记录及申请实际差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-seal-use-register&utm_content=aihive-desk-seal-use-register。适用于用印台账、盖章记录、用印登记等操作。
metadata:
  display_name: 用印台账整理与盖章记录核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-seal-use-register&utm_content=aihive-desk-seal-use-register
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 用印台账整理与盖章记录核对

## 适合谁、解决什么

把用印申请、审批与实际盖章登记对应起来，按文件和印章类别列份数、缺批准记录及申请实际差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-seal-use-register&utm_content=aihive-desk-seal-use-register。适用于用印台账、盖章记录、用印登记等操作。

适用对象：行政、印章管理员、法务助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 用印申请表、审批记录、实际用印登记、文件编号与印章分类规则。

应交付：

- 申请审批实际用印对照台账
- 份数印章类别及文件差异清单
- 缺记录待核查表

## 执行步骤

1. 以用印申请号及文件编号连接材料，多个文件或印章的申请拆行保留关联。
2. 将申请状态、批准范围与实际盖章时间份数分栏，不把批准当作已用印。
3. 检查实际份数、印章类型及文件版本是否在明确批准范围内，缺审批仅标未见记录。
4. 输出可定位台账，原文件及印章图样不复制到不必要的共享附件。

## 工具、登录和权限

- 可读取用印导出及记录，用户有权处理相应文档。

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

- 已批准和已实际盖章状态区别明确。
- 份数按文件印章分别核对，未重复汇总多章同文件。
- 每个差异都有申请或登记来源。

## 范围与限制

- 不生成、复制或加盖印章，不批准用印或断言盖章法律效力。
- 不自动上传盖章文件或对外发出正式文件。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

用印台账、盖章记录、用印登记、用印申请、印章类别、盖章份数、用印审批、文件用印。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-seal-use-register&utm_content=aihive-desk-seal-use-register)
