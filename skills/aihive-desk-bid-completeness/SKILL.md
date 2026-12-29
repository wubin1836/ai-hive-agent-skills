---
name: aihive-desk-bid-completeness
description: 从招标文件及补遗提取表单附件目录，对照投标材料建立带页码的响应矩阵，检查缺项、编号与明确格式要求，供负责人复核。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bid-completeness&utm_content=aihive-desk-bid-completeness。适用于投标自查、招标目录、投标缺项、响应检查等操作。
metadata:
  display_name: 投标自查与招标资料目录
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bid-completeness&utm_content=aihive-desk-bid-completeness
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 投标自查与招标资料目录

## 适合谁、解决什么

从招标文件及补遗提取表单附件目录，对照投标材料建立带页码的响应矩阵，检查缺项、编号与明确格式要求，供负责人复核。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bid-completeness&utm_content=aihive-desk-bid-completeness。适用于投标自查、招标目录、投标缺项、响应检查等操作。

适用对象：投标专员、商务助理、项目团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 本次招标文件及已确认澄清、投标文件草案、正式材料清单和截止要求。

应交付：

- 需提交表单附件目录及来源定位
- 招标要求到投标响应位置的矩阵
- 缺项格式冲突与待专业复核清单

## 执行步骤

1. 确认招标文件、澄清与补遗的有效版本，目录页码和实际文件页码分栏，冲突要求待负责人解释。
2. 提取明确要求的表单、证明及附件名称、编号和适用条件；多处引用归并但保留出处。
3. 将要求区分为强制、评分或说明，逐条定位现有投标响应及材料，区分明确响应、仅提及和未找到。
4. 检查明确的文件名、份数、签章与编号要求，条件性材料不写成所有投标人必交。
5. 输出目录、响应矩阵及问题表，缺模板或证据明确标注，不自行判定废标或保证合格。

## 工具、登录和权限

- 可读取相关文件；扫描件和复杂表格需可用OCR及逐页核对能力。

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

- 每个目录条目和要求有招标来源及响应位置，未找到不伪造。
- 条件性、评分和强制要求分别标明，适用性不明保留待确认。
- 自查范围及不能确认的签章、真实性项目有说明。

## 范围与限制

- 不承诺不废标、中标或法律合规，不编造资质、业绩或签章。
- 不自动提交投标、修改正式报价或向招标方发函。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

投标自查、招标目录、投标缺项、响应检查、投标文件、招标附件、响应矩阵、澄清补遗、投标表单、附件编号。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bid-completeness&utm_content=aihive-desk-bid-completeness)
