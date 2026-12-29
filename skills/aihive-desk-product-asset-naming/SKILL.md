---
name: aihive-desk-product-asset-naming
description: 依据商品主表把拍摄素材命名为可导入的SKU、角度与序号组合，保留原名映射并生成上传顺序清单，避免同名覆盖和错图；不是泛文件整理。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-asset-naming&utm_content=aihive-desk-product-asset-naming。适用于商品图命名等操作。
metadata:
  display_name: 商品图命名与SKU角度核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-asset-naming&utm_content=aihive-desk-product-asset-naming
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 商品图命名与SKU角度核对

## 适合谁、解决什么

依据商品主表把拍摄素材命名为可导入的SKU、角度与序号组合，保留原名映射并生成上传顺序清单，避免同名覆盖和错图；不是泛文件整理。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-asset-naming&utm_content=aihive-desk-product-asset-naming。适用于商品图命名等操作。

适用对象：电商运营、摄影工作室、品牌团队。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定商品素材目录、SKU主表、素材角色与排序规则、目标平台文件名限制。

应交付：

- 完成命名的商品素材副本
- 原名到新名及SKU映射表
- 上传顺序和命名冲突清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取SKU与目标命名要求，确定款号、颜色、角度、序号及扩展名的组合，生成预览并检查长度和禁用字符。
3. 从拍摄单、文件夹和可核实画面确定素材角色，无法确认所属SKU的文件单独隔离，避免用流水号掩盖未知归属。
4. 在新目录复制并改名，检测大小写冲突、重复序号、扩展名与实际格式不符；不覆盖已有文件，保存校验值与逆向映射。
5. 交付命名结果和上传清单；若授权上传，使用任务ID与校验值关联真实素材回执，按目标顺序回查，失败重试前先确认原文件是否已到达。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 商品主表与命名约定明确；未知归属保留待确认而非自动命名。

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

- 新文件名符合平台约束且唯一
- 素材内容与SKU和角度一致
- 每个新文件均可回溯原文件且校验值一致
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不覆盖原素材，不把泛批量重命名包装为商品识别成功。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

商品图命名、素材命名、上传清单、SKU命名、主图编号、图片排序、商品文件名、素材编号。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-asset-naming&utm_content=aihive-desk-product-asset-naming)
