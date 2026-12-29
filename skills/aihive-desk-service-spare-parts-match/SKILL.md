---
name: aihive-desk-service-spare-parts-match
description: 根据明确设备型号、版本和厂家批准配件表，查出可匹配的售后配件及限制，整理候选和缺少识别信息，避免仅凭外观或接口相似推荐替件。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-service-spare-parts-match&utm_content=aihive-desk-service-spare-parts-match。适用于配件匹配、配件型号等操作。
metadata:
  display_name: 售后配件匹配
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-service-spare-parts-match&utm_content=aihive-desk-service-spare-parts-match
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 售后配件匹配

## 适合谁、解决什么

根据明确设备型号、版本和厂家批准配件表，查出可匹配的售后配件及限制，整理候选和缺少识别信息，避免仅凭外观或接口相似推荐替件。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-service-spare-parts-match&utm_content=aihive-desk-service-spare-parts-match。适用于配件匹配、配件型号等操作。

适用对象：售后客服、维修门店、品牌支持。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 设备型号与版本、授权照片或序列号、厂家批准配件对应表、客户明确需求。

应交付：

- 设备到配件候选匹配表
- 兼容依据及版本限制索引
- 需补型号、接口或批准信息清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 从明确铭牌与用户资料确认完整型号和地区版本，无法识别时列待补，序列号只用于已批准查询范围。
3. 读取厂家或用户批准的配件映射，按版本、接口规格及适用条件匹配，保留原配件号与替代关系的来源。
4. 将确定匹配、条件匹配及无证据候选分开，外观相似、接口能插或电气参数部分相同不能当作兼容证明。
5. 按任务ID交付候选与待确认项；获准更新售后台账后保存真实ID与回执，不默认下单、补寄或安排维修，重复请求先查已有申请。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 必须有可核实配件映射或厂家说明；工具没有真实查询能力时不声称查到官方库存。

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

- 兼容结论有匹配完整型号的批准来源
- 条件和禁用版本没有遗漏
- 未知型号或证据不足候选未被推荐为确定可用
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不提供无证据替代或高风险维修指引，不默认购买、补发、安装或判断产品安全。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

配件匹配、售后配件、配件型号、配件清单、型号兼容、配件查询、缺件补发、配件对应。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-service-spare-parts-match&utm_content=aihive-desk-service-spare-parts-match)
