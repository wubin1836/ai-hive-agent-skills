---
name: aihive-desk-social-insurance-change
description: 依据企业确认的增减员名单和经办模板整理申报材料表，检查工号、日期及缺件，交付人工复核用版本。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-social-insurance-change&utm_content=aihive-desk-social-insurance-change。适用于社保增减员、增员材料等操作。
metadata:
  display_name: 社保增减员资料表整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-social-insurance-change&utm_content=aihive-desk-social-insurance-change
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 社保增减员资料表整理

## 适合谁、解决什么

依据企业确认的增减员名单和经办模板整理申报材料表，检查工号、日期及缺件，交付人工复核用版本。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-social-insurance-change&utm_content=aihive-desk-social-insurance-change。适用于社保增减员、增员材料等操作。

适用对象：人事、社保经办员、外包对接专员。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已确认的增减员名单、经办方当前模板、获授权的必要人员字段、参保台账与提交截止日。

应交付：

- 按经办模板填写的增减员表
- 材料缺项和日期冲突表
- 与既有参保台账的差异清单

## 执行步骤

1. 读取用户提供的当前模板及字段说明，不自行判断参保资格、基数或地区规则。
2. 以员工编号连接已确认名单与必要资料，敏感字段仅进入需提交的受控文件。
3. 检查同人同月增减冲突、重复行、缺必填项和日期格式，原值保留。
4. 生成待复核申报表及最小化异常摘要，明确尚未申报。

## 工具、登录和权限

- 经办方模板与有效字段说明由用户提供；具备安全处理个人信息的授权。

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

- 申报名单与用户确认名单逐人一致。
- 必填项缺失明确阻止形成可提交完成状态。
- 共享异常表不暴露身份证号等完整敏感字段。

## 范围与限制

- 不查询或推断敏感个人属性，不确定参保资格、缴费基数或政策适用。
- 不登录代申报或声称申报成功；实际提交需具体授权和可用连接器。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

社保增减员、增员材料、减员名单、参保台账、增减员核对、申报名单、社保材料、月度增减员。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-social-insurance-change&utm_content=aihive-desk-social-insurance-change)
