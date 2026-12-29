---
name: aihive-desk-dealer-material-update
description: 把批准的产品参数、素材和服务说明变化对应到指定经销商资料包，生成按渠道的更新清单、差异和新版副本，保留版本回执，不默认群发、改价或删除经销商旧文件。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-dealer-material-update&utm_content=aihive-desk-dealer-material-update。适用于经销资料、渠道资料、资料更新等操作。
metadata:
  display_name: 经销资料更新
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-dealer-material-update&utm_content=aihive-desk-dealer-material-update
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 经销资料更新

## 适合谁、解决什么

把批准的产品参数、素材和服务说明变化对应到指定经销商资料包，生成按渠道的更新清单、差异和新版副本，保留版本回执，不默认群发、改价或删除经销商旧文件。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-dealer-material-update&utm_content=aihive-desk-dealer-material-update。适用于经销资料、渠道资料、资料更新等操作。

适用对象：品牌渠道、销售支持、经销运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准新版资料、旧版资料清单、经销商或渠道范围、产品授权范围、交付约定。

应交付：

- 按渠道组织的新版资料副本
- 旧版到新版差异及替换清单
- 渠道交付状态与待确认记录

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认本次产品版本及获准渠道，建立经销商资料包到产品SKU和附件的对应；不将所有联系人默认纳入更新对象。
3. 对照批准新版找参数、包装或服务说明变化，保留生效日期和旧版关系；不同渠道专属资料不得混装。
4. 按渠道生成新版副本和应替换目录，核对附件完整、敏感内部备注与授权范围；价格附件只引用批准文件，不计算或改定价格。
5. 按任务ID交付更新包；如用户明确授权向已有合作方交付，逐目标保存真实发送或上传回执，不把已发送当对方已更新，未知状态先查原记录防重复。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 明确已有合作方及本次授权交付范围；没有通信连接时只交付本地包和发送草稿。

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

- 每个资料包只包含该渠道获准产品与版本
- 替换清单可追溯旧文件及批准新版
- 生成、交付和对方确认更新状态分开
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认群发或拓客、不删除对方文件、不调整渠道价格，不推定经销商已执行更新。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

经销资料、渠道资料、资料更新、经销商资料、产品资料更新、渠道附件、旧版替换、资料版本。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-dealer-material-update&utm_content=aihive-desk-dealer-material-update)
