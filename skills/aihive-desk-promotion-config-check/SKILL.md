---
name: aihive-desk-promotion-config-check
description: 对照已批准活动方案检查优惠券、满减、门槛、商品范围和生效时间的配置草稿，模拟明确规则下的优惠结果，找出叠加冲突和无法使用的条件，不代发布活动。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-promotion-config-check&utm_content=aihive-desk-promotion-config-check。适用于优惠券检查、活动核对、满减检查等操作。
metadata:
  display_name: 优惠活动核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-promotion-config-check&utm_content=aihive-desk-promotion-config-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 优惠活动核对

## 适合谁、解决什么

对照已批准活动方案检查优惠券、满减、门槛、商品范围和生效时间的配置草稿，模拟明确规则下的优惠结果，找出叠加冲突和无法使用的条件，不代发布活动。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-promotion-config-check&utm_content=aihive-desk-promotion-config-check。适用于优惠券检查、活动核对、满减检查等操作。

适用对象：电商运营、门店商家。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已批准活动规则、配置草稿或导出、适用SKU、时区与活动时间、平台当前规则。

应交付：

- 活动方案与配置对照表
- 边界用例及优惠计算核对表
- 冲突、漏配与待确认规则清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取批准方案与当前平台规则，确认金额口径、时区、适用对象和活动范围；配置不可读时只核对用户提供的草稿。
3. 逐项对照满额门槛、优惠值、券量、领取与使用时间、SKU排除和会员条件，保留原值与期望值。
4. 在本地模拟低于门槛、刚达门槛、退款后变化等用户指定用例；叠加规则未明确时标为未知，不实际下单测试。
5. 按任务ID交付差异和修改预览；获准保存配置后记录真实活动ID和回执并回读，启用、发布或派券另行确认，未知状态先查原活动。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需要真实活动方案和适用平台规则；规则可能变化时记录来源日期。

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

- 计算用例采用真实批准规则及金额精度
- 领取和使用时间及时区没有混淆
- 未明确叠加规则不被当作确定折扣
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不判断宣传合法性、不默认发券、发布活动、改价或为测试下单。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

优惠券检查、活动核对、满减检查、优惠门槛、优惠叠加、活动时间、促销配置、券用不了。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-promotion-config-check&utm_content=aihive-desk-promotion-config-check)
