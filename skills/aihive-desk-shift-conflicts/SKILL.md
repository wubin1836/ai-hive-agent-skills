---
name: aihive-desk-shift-conflicts
description: 检查现有排班表中的班次重叠、休假冲突和岗位缺员，生成可定位的冲突清单及待确认调整表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shift-conflicts&utm_content=aihive-desk-shift-conflicts。适用于排班冲突、空岗检查等操作。
metadata:
  display_name: 排班冲突检查与空岗清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shift-conflicts&utm_content=aihive-desk-shift-conflicts
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 排班冲突检查与空岗清单

## 适合谁、解决什么

检查现有排班表中的班次重叠、休假冲突和岗位缺员，生成可定位的冲突清单及待确认调整表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shift-conflicts&utm_content=aihive-desk-shift-conflicts。适用于排班冲突、空岗检查等操作。

适用对象：门店店长、排班员、班组长。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 现有排班表、员工岗位或资格清单、获批休假、最低岗位人数及休息规则。

应交付：

- 逐时段排班冲突表
- 空岗和资格缺口清单
- 待确认的调整建议副本

## 执行步骤

1. 把各格式班次转成起止时间区间，确认跨夜与时区，保留原班次名。
2. 按员工检测时间重叠、休假占用及用户规定的休息间隔。
3. 按岗位和时段核对最低人数，只依据已提供的资格信息判断可排范围。
4. 在副本中列可行调班选项及受影响班次，不覆盖发布版本。

## 工具、登录和权限

- 可读取排班表；用户确认岗位人数与资格规则。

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

- 每个冲突包含人员编号、时间段和对应规则。
- 跨夜班覆盖区间与原排班一致。
- 建议调整经过同一组约束复检，无法满足明确标注。

## 范围与限制

- 不根据年龄、性别等敏感属性分配班次；不判断劳动法规合规。
- 不默认发布排班或通知人员，正式调整由负责人确认。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

排班冲突、空岗检查、班次重叠、排班表检查、休假冲突、值班安排、换班记录、班组排班。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shift-conflicts&utm_content=aihive-desk-shift-conflicts)
