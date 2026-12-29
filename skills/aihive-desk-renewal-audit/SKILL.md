---
name: aihive-desk-renewal-audit
description: 依据用户账单与订阅收据识别周期扣款候选，核对服务、金额、续期时间和官方管理入口，输出待确认清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-renewal-audit&utm_content=aihive-desk-renewal-audit
  配合文件及官方资料读取工具处理，不把周期相近交易直接认定为自动续费。适用于订阅扣款、连续包月等操作。
metadata:
  display_name: 个人连续包月与订阅扣款核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-renewal-audit&utm_content=aihive-desk-renewal-audit
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 个人连续包月与订阅扣款核对

## 适合谁、解决什么

依据用户账单与订阅收据识别周期扣款候选，核对服务、金额、续期时间和官方管理入口，输出待确认清单。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-renewal-audit&utm_content=aihive-desk-renewal-audit 配合文件及官方资料读取工具处理，不把周期相近交易直接认定为自动续费。适用于订阅扣款、连续包月等操作。

适用对象：想了解持续扣款和订阅开销的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获准账单、订阅收据或设置截图
- 统计月份、需要核对的服务

应交付：

- 订阅与周期扣款候选表
- 来源证据和官方管理入口
- 无法确定项

## 执行步骤

1. 从实际交易和收据提取服务名、交易号、金额及收费日期。
2. 按商户与周期提出候选，分开确认订阅与仅凭账单推测的项。
3. 核对试用转付费、年付与价格变化，不将一次性分期当订阅。
4. 使用用户提供设置或当前官方资料定位管理入口并记录来源。
5. 输出观察到的扣款历史与明确下一续期，未知日期不预测成事实。

## 工具、登录和权限

- 账单或订阅记录读取能力
- 查入口需官方资料浏览工具；缺依赖就标未核验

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

- 候选与已确认订阅分开
- 下次扣款日期有明确依据
- 官方入口不是广告或钓鱼链接

## 范围与限制

- 不取消订阅、停付、更改套餐或索取支付凭据
- 不承诺退款，不提供个性化财务规划

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

自动续费、订阅扣款、连续包月、会员续费、重复订阅、周期扣费、续费日期、取消续费入口。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-renewal-audit&utm_content=aihive-desk-renewal-audit)
