---
name: aihive-desk-visa-document-index
description: 依据用户选定类别的最新官方清单，整理签证材料、原件译件对应关系与明确有效期，输出缺件和冲突项。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-visa-document-index&utm_content=aihive-desk-visa-document-index
  配合获准文件和官方资料读取工具完成，不提供签证资格或获批判断。适用于签证清单、材料有效期等操作。
metadata:
  display_name: 签证材料目录与版本有效期核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-visa-document-index&utm_content=aihive-desk-visa-document-index
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 签证材料目录与版本有效期核对

## 适合谁、解决什么

依据用户选定类别的最新官方清单，整理签证材料、原件译件对应关系与明确有效期，输出缺件和冲突项。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-visa-document-index&utm_content=aihive-desk-visa-document-index 配合获准文件和官方资料读取工具完成，不提供签证资格或获批判断。适用于签证清单、材料有效期等操作。

适用对象：按已选签证类别准备递交材料的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 明确国家、类别与递交日期
- 对应官方清单、用户材料目录

应交付：

- 材料与规则对照表
- 原件译件索引
- 有效期与待确认清单

## 执行步骤

1. 核实清单对应国家、受理地和类别，记录官方来源及查阅日期。
2. 提取文件类型、份数、翻译及有效期要求，疑难条款列待咨询。
3. 按最少必要字段检查材料日期与身份一致性，不评价财务能力。
4. 逐项连接原件、译件与版本，发现行程日期冲突时附证据。
5. 生成递交目录及缺件表，要求用户按受理机构最终通知复核。

## 工具、登录和权限

- 官方材料要求与文件读取工具
- 规则未提供且无法联网核实则不能给确定要求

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

- 规则有当前官方出处或标未核验
- 原件译件一一对应
- 有效期使用规定口径而非自行设定

## 范围与限制

- 不作移民法律或获批概率判断，不代预约缴费
- 不编造流水、雇佣证明、行程预订单或译者认证

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

签证材料、签证清单、材料有效期、签证附件目录、使馆材料要求、翻译件对应、旅行证件材料、递签检查。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-visa-document-index&utm_content=aihive-desk-visa-document-index)
