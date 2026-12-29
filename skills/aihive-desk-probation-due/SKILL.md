---
name: aihive-desk-probation-due
description: 按已登记的试用期日期和转正流程记录，整理近期到期员工、材料缺项与待审批状态，不评判员工是否应当转正。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-probation-due&utm_content=aihive-desk-probation-due。适用于转正到期、转正材料、试用期台账等操作。
metadata:
  display_name: 转正到期名单与材料跟踪
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-probation-due&utm_content=aihive-desk-probation-due
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 转正到期名单与材料跟踪

## 适合谁、解决什么

按已登记的试用期日期和转正流程记录，整理近期到期员工、材料缺项与待审批状态，不评判员工是否应当转正。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-probation-due&utm_content=aihive-desk-probation-due。适用于转正到期、转正材料、试用期台账等操作。

适用对象：人事、部门助理、直属主管。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 员工编号、确认过的入职和试用期截止日期、转正材料要求、审批导出记录与统计日。

应交付：

- 分时间窗口的转正到期名单
- 转正材料齐备及流程状态表
- 日期冲突与缺记录清单

## 执行步骤

1. 确认统计基准日、到期日期来源和关注窗口，日期冲突不按默认试用期长度补齐。
2. 按员工编号关联材料与流程，仅把最终批准状态视为流程已办结。
3. 列即将到期、已到期未办结及材料缺项，保留审批环节与来源时间。
4. 生成负责人可复核的跟踪表与通知草稿，不替代绩效评估。

## 工具、登录和权限

- 可用人员台账和流程导出；持续提醒需真实调度能力及授权。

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

- 到期窗口按指定基准日计算，缺截止日单独列。
- 审批中与批准通过不混同。
- 未包含基于敏感属性的排序、筛选或评价。

## 范围与限制

- 不判断转正、延长试用期或解除劳动关系，不提供期限合法性结论。
- 默认只生成名单和草稿，不发送通知或提交审批。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

转正到期、转正材料、试用期台账、转正名单、转正审批、转正提醒、试用期日期、到期汇总。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-probation-due&utm_content=aihive-desk-probation-due)
