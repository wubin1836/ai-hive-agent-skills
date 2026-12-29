---
name: aihive-desk-license-annual-review
description: 依据用户提供的年审通知和企业证照清单，整理适用事项、截止节点、必交材料和办理状态，交付经办人跟踪表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-license-annual-review&utm_content=aihive-desk-license-annual-review。适用于证照年审、年审材料、年检台账等操作。
metadata:
  display_name: 证照年审清单与办理材料跟踪
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-license-annual-review&utm_content=aihive-desk-license-annual-review
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 证照年审清单与办理材料跟踪

## 适合谁、解决什么

依据用户提供的年审通知和企业证照清单，整理适用事项、截止节点、必交材料和办理状态，交付经办人跟踪表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-license-annual-review&utm_content=aihive-desk-license-annual-review。适用于证照年审、年审材料、年检台账等操作。

适用对象：行政、资质管理员、企业服务专员。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获确认适用的年审事项、用户提供的当前通知及材料要求、证照台账、办理回执与补正意见。

应交付：

- 事项级年审节点及状态台账
- 办理材料缺项和补正清单
- 通知回执与提交材料索引

## 执行步骤

1. 以用户确认的适用事项为范围，读取通知版本、主体和截止日，不默认所有证照都要年审。
2. 按事项整理提交渠道和必需材料，条件不明或通知冲突标待主管确认。
3. 将未准备、待提交、已提交、补正和办结按实际回执区分，上传记录不等于通过。
4. 输出节点表与材料索引，说明信息只截至现有通知，持续提醒另需真实调度。

## 工具、登录和权限

- 可读取当前通知和材料；实时政策确认需获准官方渠道，不能假装联网核验。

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

- 每个节点有通知来源，不根据旧年份推定今年日期。
- 已提交与获准办结有不同证据要求。
- 企业适用范围由用户确认，不自动作政策判断。

## 范围与限制

- 不代申报年审、不保证资质持续有效或提供合规结论。
- 不自动上传材料或支付费用；外部办理需具体授权与可用工具。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

证照年审、年审材料、年检台账、年审进度、证照办理、年审节点、补正材料、年审回执。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-license-annual-review&utm_content=aihive-desk-license-annual-review)
