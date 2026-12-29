---
name: aihive-desk-application-docs
description: 以实际报名通知为准，将必交、条件提交与可选材料逐项对应现有文件，标出缺件、过期和文件规格问题。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-application-docs&utm_content=aihive-desk-application-docs
  配合文件读取及必要识别工具完成，不代填虚假信息或默认提交报名。适用于报名材料、缺件检查等操作。
metadata:
  display_name: 报名材料清单与缺件核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-application-docs&utm_content=aihive-desk-application-docs
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 报名材料清单与缺件核对

## 适合谁、解决什么

以实际报名通知为准，将必交、条件提交与可选材料逐项对应现有文件，标出缺件、过期和文件规格问题。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-application-docs&utm_content=aihive-desk-application-docs 配合文件读取及必要识别工具完成，不代填虚假信息或默认提交报名。适用于报名材料、缺件检查等操作。

适用对象：办理考试、活动或资格报名的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 本次正式报名通知或截图
- 用户选定报名类别、材料目录

应交付：

- 要求到文件的对应清单
- 缺件与格式问题表
- 最终人工提交检查表

## 执行步骤

1. 确认通知对应批次、类别和截止日期，旧通知不代替本次规则。
2. 提取必交、条件提交、有效期及大小格式要求，附原文位置。
3. 盘点授权材料并核对姓名、用途和关键日期，敏感号码最小读取。
4. 将每条要求映射具体文件，缺件、疑似替代及内容不符分开。
5. 输出提交顺序和待确认事项，变更材料后只重检受影响项。

## 工具、登录和权限

- 报名原文和材料格式读取能力
- 截图需实际OCR；无正式规则时仅做暂定清单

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

- 每条要求有通知依据
- 条件材料未被一律当必交
- 缺失项没有用生成内容冒充证明

## 范围与限制

- 不办理报名、不支付费用或替用户作资格承诺
- 不判断法律资格或保证审核通过

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

报名材料、材料清单、缺件检查、考试报名材料、报名附件、材料有效期、报名提交核对、材料命名要求。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-application-docs&utm_content=aihive-desk-application-docs)
