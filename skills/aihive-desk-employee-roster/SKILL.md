---
name: aihive-desk-employee-roster
description: 核对花名册与入离职、调岗记录，生成截至指定日期的在职名单、异动轨迹和重复工号问题表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-employee-roster&utm_content=aihive-desk-employee-roster。适用于员工花名册、人员异动、人事台账等操作。
metadata:
  display_name: 员工花名册核对与异动记录
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-employee-roster&utm_content=aihive-desk-employee-roster
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 员工花名册核对与异动记录

## 适合谁、解决什么

核对花名册与入离职、调岗记录，生成截至指定日期的在职名单、异动轨迹和重复工号问题表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-employee-roster&utm_content=aihive-desk-employee-roster。适用于员工花名册、人员异动、人事台账等操作。

适用对象：人事、行政、人力运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 原花名册、入职离职和调岗的有效记录、人员唯一编号、组织映射与统计截止日。

应交付：

- 指定日期员工花名册副本
- 人员异动流水
- 重复工号和状态冲突表

## 执行步骤

1. 明确在职统计口径、组织编码和唯一人员键，保留原表版本。
2. 按异动生效日顺序应用获确认的入职、离职及调岗记录，区分录入日。
3. 检查重复工号、同人多个部门、离职后仍在职及未来生效记录。
4. 导出最小必要字段的花名册及变更流水，提供人数变动勾稽。

## 工具、登录和权限

- 可读取表格并保留编号的前导零；用户确认人员和组织映射。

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

- 期初人数加入职减离职与期末人数一致，口径例外有说明。
- 调岗只改变归属不重复增加人数。
- 每个被更新字段可追溯有效记录。

## 范围与限制

- 不推断员工敏感属性、工作表现或劳动关系真实性。
- 不覆盖HR系统，不把敏感证件字段默认导出至共享名单。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

员工花名册、人员异动、人事台账、在职名单、工号核对、部门调整、入离职变动、人员名册。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-employee-roster&utm_content=aihive-desk-employee-roster)
