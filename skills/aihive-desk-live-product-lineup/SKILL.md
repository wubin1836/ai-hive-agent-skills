---
name: aihive-desk-live-product-lineup
description: 按用户已选商品、批准价格、库存和直播时段整理排品表，关联讲解资料、商品编号及备用安排，检查缺价、缺图和重复商品，不创作整套脚本或替主播上架。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-lineup&utm_content=aihive-desk-live-product-lineup。适用于直播排品、直播货盘等操作。
metadata:
  display_name: 直播排品
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-lineup&utm_content=aihive-desk-live-product-lineup
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 直播排品

## 适合谁、解决什么

按用户已选商品、批准价格、库存和直播时段整理排品表，关联讲解资料、商品编号及备用安排，检查缺价、缺图和重复商品，不创作整套脚本或替主播上架。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-lineup&utm_content=aihive-desk-live-product-lineup。适用于直播排品、直播货盘等操作。

适用对象：直播运营、个体主播、商家。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已选直播商品、SKU与批准价格、库存时点、直播时段、排序约束及既有资料。

应交付：

- 带商品编号和时段的排品表
- 资料与商品链接索引
- 缺项、冲突及备用品待确认表

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 确认本场直播清单及排序约束，锁定商品ID、规格、批准价格和库存快照；未选入商品不自动加入货盘。
3. 按时段、用户明确的重点和商品依赖组织顺序，保留预估与确定时间差别，不把经验猜测写成销售预测。
4. 关联讲解资料、商品链接和已批准活动条件，检查一品多规格、同款重复编号、缺库存及前后时段冲突。
5. 按任务ID交付排品表与缺口；获准保存后台草稿时记录场次ID、真实回执并回读，挂载商品或开播发布需明确授权，重试先查原场次。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 仅引用批准价格和已有资料；后台操作取决于当前可用连接，不保证原生直播平台插件。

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

- 商品编号、SKU、价格和活动条件一致
- 时段总长及必要间隔可容纳排品
- 排品中的资料链接可读取且未混入其他场次
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不默认发布直播、挂车、改价或承诺销量，不生成未证实卖点。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

直播排品、排品表、直播货盘、直播商品、上播顺序、直播清单、货盘整理、商品讲解顺序。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-lineup&utm_content=aihive-desk-live-product-lineup)
