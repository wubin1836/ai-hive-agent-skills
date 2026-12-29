---
name: aihive-desk-groupbuy-package-check
description: 对照已批准门店套餐清单核查团购草稿的包含项目、数量、适用门店、预约要求、使用时间和限制条件，定位口径不一致，交付修订草稿，不默认上架套餐。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-groupbuy-package-check&utm_content=aihive-desk-groupbuy-package-check。适用于套餐核对、团购上架等操作。
metadata:
  display_name: 团购套餐核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-groupbuy-package-check&utm_content=aihive-desk-groupbuy-package-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 团购套餐核对

## 适合谁、解决什么

对照已批准门店套餐清单核查团购草稿的包含项目、数量、适用门店、预约要求、使用时间和限制条件，定位口径不一致，交付修订草稿，不默认上架套餐。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-groupbuy-package-check&utm_content=aihive-desk-groupbuy-package-check。适用于套餐核对、团购上架等操作。

适用对象：餐饮、美业、门店团购运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准套餐及价格、门店范围、可用时段和预约规则、目标团购草稿。

应交付：

- 套餐内容和使用条件对照表
- 缺项、冲突与修订草稿
- 门店及时段适用清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认套餐版本、适用门店和用户已批准价格，读取目标页面或导出，区分套餐包含项、可选项及另收费项目。
3. 逐项核对项目名称、数量、单位和替换规则，检查图片展示内容与实际包含项的差别，未确认替代项目留空。
4. 核对营业时段、预约提前量、节假日限制、使用期限及次数，标记互相冲突或未写明条件，不自行制定退改规则。
5. 按任务ID交付修改预览；获准保存草稿后记录真实套餐ID和回执并复查，发布、开售或改价格需单独确认，超时先查当前版本。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 有真实套餐及使用条件来源；平台要求采用当前可验证模板。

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

- 包含、可选和另付费项目没有混写
- 适用门店与时段可被明确判断
- 价格和退改条件仅引用批准来源
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认上架、售卖、核销或退款，不用宣传图片推断实际服务承诺。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

团购套餐、套餐核对、团购上架、套餐明细、使用须知、团购规则、核销条件、套餐漏项。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-groupbuy-package-check&utm_content=aihive-desk-groupbuy-package-check)
