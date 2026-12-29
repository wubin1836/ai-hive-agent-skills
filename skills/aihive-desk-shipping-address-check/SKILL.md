---
name: aihive-desk-shipping-address-check
description: 检查订单收货信息是否缺姓名、联系方式、省市区或详细地址，标记明显矛盾和需要客户确认的项，生成可回填草稿；不猜门牌或擅自联系收件人。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipping-address-check&utm_content=aihive-desk-shipping-address-check。适用于地址核对、收货地址、地址补全等操作。
metadata:
  display_name: 收货地址核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipping-address-check&utm_content=aihive-desk-shipping-address-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 收货地址核对

## 适合谁、解决什么

检查订单收货信息是否缺姓名、联系方式、省市区或详细地址，标记明显矛盾和需要客户确认的项，生成可回填草稿；不猜门牌或擅自联系收件人。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipping-address-check&utm_content=aihive-desk-shipping-address-check。适用于地址核对、收货地址、地址补全等操作。

适用对象：客服、小商家、履约团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 授权订单地址表、原始客户确认消息、平台地址字段规则、允许的标准化范围。

应交付：

- 地址问题清单与风险分级
- 可确认的标准化回填草稿
- 需要客户补充的字段清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按订单ID保留原地址，解析姓名、联系方式、省市区、街道和门牌；空值、截断和脱敏号码分别标注。
3. 对照可靠行政区划来源与用户消息检查城市层级矛盾，保留来源日期；无法确证的地名不自动纠正。
4. 仅标准化已明确的空格、字段拆分和写法，涉及省市、门牌或收件人的实质变更列为待确认，不外推私人地址。
5. 按任务ID交付原值与建议值对照；获准回填后记录订单ID和真实回执并回读，状态未知先查已有地址，避免覆写客户新修改。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅使用本次获准地址数据；区划查询需要真实可用来源并最小化上传个人信息。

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

- 原地址完整保留且每条建议有依据
- 未知门牌或收件信息未被猜测补齐
- 平台最新值与拟修改基线冲突时停止该条写入
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不查找个人其他地址、不默认发消息或拨电话，不保证投递成功。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

地址核对、收货地址、地址补全、地址缺失、省市区核对、发货地址检查、订单地址、收件信息。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-shipping-address-check&utm_content=aihive-desk-shipping-address-check)
