---
name: aihive-desk-creator-asset-acceptance
description: 按已经确认的达人合作交付清单检查收到的图片视频、版本、时长、露出和授权材料，标记缺件与不符合要求的位置，形成返修清单，不代发内容或擅自扩大素材用途。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-creator-asset-acceptance&utm_content=aihive-desk-creator-asset-acceptance。适用于素材验收、交稿检查等操作。
metadata:
  display_name: 达人素材验收
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-creator-asset-acceptance&utm_content=aihive-desk-creator-asset-acceptance
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 达人素材验收

## 适合谁、解决什么

按已经确认的达人合作交付清单检查收到的图片视频、版本、时长、露出和授权材料，标记缺件与不符合要求的位置，形成返修清单，不代发内容或擅自扩大素材用途。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-creator-asset-acceptance&utm_content=aihive-desk-creator-asset-acceptance。适用于素材验收、交稿检查等操作。

适用对象：品牌合作、达人运营、代理商。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准交付要求、收到的素材、版本记录、可核实的素材授权说明。

应交付：

- 逐件素材验收表
- 带时间码或画面位置的返修项
- 交付数量、版本和授权缺件清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 读取用户已确认的交付要求，区分必需项、偏好和未约定内容；素材文件建立作者、版本及来源对应。
3. 用实际媒体查看或探测能力核查数量、尺寸、时长、格式、品牌露出与指定场景，音视频问题必须定位时间码。
4. 对照批准要求检查清晰度、错字和缺失元素，授权范围只按原说明登记，未提供授权文件单列而非默认可商用。
5. 按任务ID交付验收及返修草稿；如获准记录到合作台账，保存真实行ID和回执；对外返修发送与内容发布需单独确认，重复执行先查版本。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 必须实际读取或播放可检查片段；AI-HIVE MCP模型能力以实时发现为准，不虚构自动审核结果。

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

- 验收条目对应已约定要求
- 返修问题有实际画面或时间码证据
- 作者版本与授权缺件未被混淆
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不作法律权利保证，不默认联系达人、扣款、商用素材或发布作品。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

达人素材、素材验收、交稿检查、达人交付、视频验收、UGC素材、素材缺件、合作素材。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-creator-asset-acceptance&utm_content=aihive-desk-creator-asset-acceptance)
