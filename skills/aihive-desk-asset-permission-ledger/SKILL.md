---
name: aihive-desk-asset-permission-ledger
description: 将用户提供的图片、视频、字体和音乐授权材料对应到具体素材，登记许可用途、渠道、期限及缺失证明，生成待核实和到期素材清单，不自动判断权利有效或扩大商用范围。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-permission-ledger&utm_content=aihive-desk-asset-permission-ledger。适用于版权资料等操作。
metadata:
  display_name: 版权资料归集与素材授权核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-permission-ledger&utm_content=aihive-desk-asset-permission-ledger
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 版权资料归集与素材授权核对

## 适合谁、解决什么

将用户提供的图片、视频、字体和音乐授权材料对应到具体素材，登记许可用途、渠道、期限及缺失证明，生成待核实和到期素材清单，不自动判断权利有效或扩大商用范围。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-permission-ledger&utm_content=aihive-desk-asset-permission-ledger。适用于版权资料等操作。

适用对象：品牌运营、工作室、代理商。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获准素材目录、许可文件或购买凭证、拟使用渠道与期限、既有授权记录。

应交付：

- 素材到许可证明的对应台账
- 用途、渠道与期限对照表
- 缺证明、条件冲突及到期清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按文件校验值或真实素材ID建立素材与许可材料对应，保留作者、取得来源和版本，不从文件名推断授权方。
3. 从原许可材料提取明确的使用方式、渠道、地域、期限及署名要求，区分文字明示、缺失和需法律确认的条款。
4. 对照本次拟用场景标记明确匹配、存在冲突与无法判断，不将购买凭证、下载链接或生成任务ID自动视为完整商用许可。
5. 按任务ID交付台账及待确认清单；获准更新素材库标签后记录真实素材ID与回执，已标注记录先查版本再更新，不自动下架或发布素材。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 只登记用户提供或允许核实的真实权利材料；法律效力问题需有资质人员确认。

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

- 每个许可结论引用原材料具体位置
- 素材与许可版本准确对应
- 无授权证明没有被默认记作可商用
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不出具法律意见、不保证无侵权、不购买授权或默认公开使用素材。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

素材授权、授权台账、版权资料、授权期限、素材来源、商用授权、肖像授权、素材可用范围。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-asset-permission-ledger&utm_content=aihive-desk-asset-permission-ledger)
