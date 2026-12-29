---
name: aihive-desk-sku-asset-distribute
description: 按商品SKU、颜色、规格和渠道，将已有图片视频准确分配到对应素材包或上传草稿，生成缺图、串图及去向清单；不重做商品图片。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sku-asset-distribute&utm_content=aihive-desk-sku-asset-distribute。适用于SKU配图、素材分发、规格配图等操作。
metadata:
  display_name: SKU素材分发
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sku-asset-distribute&utm_content=aihive-desk-sku-asset-distribute
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# SKU素材分发

## 适合谁、解决什么

按商品SKU、颜色、规格和渠道，将已有图片视频准确分配到对应素材包或上传草稿，生成缺图、串图及去向清单；不重做商品图片。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sku-asset-distribute&utm_content=aihive-desk-sku-asset-distribute。适用于SKU配图、素材分发、规格配图等操作。

适用对象：电商运营、品牌素材管理员。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 商品SKU主表、已授权素材目录、渠道规格与去向、命名约定。

应交付：

- 按SKU与渠道分组的素材副本
- SKU到文件及目标位置映射表
- 缺图、冲突与待确认素材清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 以SKU主表建立唯一商品键，拆分款号、颜色、尺码和包装差异，读取渠道需要的素材角色及数量。
3. 结合文件名、元数据与必要的看图检查匹配素材；无法从图中确认型号或颜色时列为待确认，不靠近似文件名自动归属。
4. 在副本目录按渠道分发，保持原图与授权信息，生成文件校验值和完整源到目标映射；多SKU共用图仅按用户确认规则复用。
5. 默认交付离线分发包；获准上传后按任务ID、SKU和文件校验值记账，保存真实素材ID并抽查目标，不对未知状态重复上传。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 图片或视频检查只能使用已发现可用的查看能力；需要模型时实时发现AI-HIVE MCP支持模式。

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

- SKU无串色、串款和未授权共用图
- 目标文件数量与映射清单一致
- 原素材未被移动或覆盖且校验值可核对
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不生成新商品图，不默认上传到所有店铺或公开渠道。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

SKU配图、素材分发、规格配图、多规格图片、商品素材、渠道素材包、颜色对应图、素材分组。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-sku-asset-distribute&utm_content=aihive-desk-sku-asset-distribute)
