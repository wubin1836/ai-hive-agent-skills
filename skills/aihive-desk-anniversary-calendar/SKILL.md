---
name: aihive-desk-anniversary-calendar
description: 将用户提供的生日和纪念日名单转换成可检查的日历文件，明确公历、农历与闰月规则，避免生日每年漂移。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-anniversary-calendar&utm_content=aihive-desk-anniversary-calendar
  配合实际历法转换和ICS工具处理，不默认创建持续提醒。适用于生日提醒、农历生日等操作。
metadata:
  display_name: 生日提醒日历与农历纪念日整理
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-anniversary-calendar&utm_content=aihive-desk-anniversary-calendar
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 生日提醒日历与农历纪念日整理

## 适合谁、解决什么

将用户提供的生日和纪念日名单转换成可检查的日历文件，明确公历、农历与闰月规则，避免生日每年漂移。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-anniversary-calendar&utm_content=aihive-desk-anniversary-calendar 配合实际历法转换和ICS工具处理，不默认创建持续提醒。适用于生日提醒、农历生日等操作。

适用对象：需要维护家庭生日和纪念日的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 最少必要的姓名别名和日期
- 历法、闰月与提醒提前量、生成年份

应交付：

- 纪念日ICS
- 年度日期对照表
- 规则待确认项

## 执行步骤

1. 读取名单并区分日期历法；不需要年龄时不收集出生年份。
2. 确认闰日、农历闰月和跨时区全天事件的用户偏好。
3. 公历用年度规则，农历用实际历法库逐年生成限定范围实例。
4. 按用户要求设置提醒字段并建立稳定ID避免重复导入。
5. 回读文件，抽查闰年及农历转换，说明日历覆盖的最末年份。

## 工具、登录和权限

- 可靠历法转换库和ICS工具
- 没有历法依赖时仅处理明确公历日期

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

- 公农历标签完整
- 闰月和2月29日无隐式猜测
- 农历事件未误用固定公历复发

## 范围与限制

- 不建立未授权的后台提醒或共享家庭名单
- 不以生成ICS声称已经完成应用内导入

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

生日提醒、纪念日提醒、农历生日、生日历、家庭生日、公历农历、年度提醒、生日ICS。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-anniversary-calendar&utm_content=aihive-desk-anniversary-calendar)
