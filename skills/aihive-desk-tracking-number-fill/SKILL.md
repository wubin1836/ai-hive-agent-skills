---
name: aihive-desk-tracking-number-fill
description: 把已有运单清单匹配到原订单，区分拆单、重复单号和未匹配项，生成平台回填草稿；用户确认后才按实际可用连接写入并核验回执。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-tracking-number-fill&utm_content=aihive-desk-tracking-number-fill。适用于单号回填、物流回填、快递匹配等操作。
metadata:
  display_name: 快递单号回填
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-tracking-number-fill&utm_content=aihive-desk-tracking-number-fill
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 快递单号回填

## 适合谁、解决什么

把已有运单清单匹配到原订单，区分拆单、重复单号和未匹配项，生成平台回填草稿；用户确认后才按实际可用连接写入并核验回执。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-tracking-number-fill&utm_content=aihive-desk-tracking-number-fill。适用于单号回填、物流回填、快递匹配等操作。

适用对象：电商运营、客服、仓库。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 运单表、原订单表、快递公司映射、目标回填模板、已有物流记录。

应交付：

- 按目标模板生成的回填草稿
- 订单到包裹及运单映射表
- 冲突、重复与未匹配清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 优先按订单号和包裹号关联运单，保留前导零和原始字符串；只有收件人姓名相同不能视为同单。
3. 核对快递公司代码、单号格式、一单多包与多单合包规则，将已回填且值不同的条目列为冲突。
4. 生成修改前后预览，区分新增、无须更新及待确认条目；检查回填是否同时触发发货或通知，明确实际副作用。
5. 获准后按确认批次执行，记录任务ID、订单ID、运单号和真实回执并回读；超时先查已有物流，不能重复触发发货通知。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 写入前需有目标平台真实模板或可用连接，明确是否伴随发货状态变化。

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

- 运单完整保留字符且匹配到真实订单
- 一单多包没有丢失或覆盖旧运单
- 写入结果以平台回读或回执验证，草稿与完成分开
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 无授权只交付草稿；不默认触发发货、客户通知、购单或重新下单。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

单号回填、物流回填、快递匹配、订单填单号、运单导入、物流单号、发货表回填、单号核对。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-tracking-number-fill&utm_content=aihive-desk-tracking-number-fill)
