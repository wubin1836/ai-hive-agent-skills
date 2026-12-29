---
name: aihive-desk-supplier-files
description: 按供应商编号归集授权资料，整理主体名称、联系人、业务资料和证照版本，标出缺件、失效日期及冲突信息。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-supplier-files&utm_content=aihive-desk-supplier-files。适用于供应商档案、供方台账等操作。
metadata:
  display_name: 供应商档案归集与资料更新表
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-supplier-files&utm_content=aihive-desk-supplier-files
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 供应商档案归集与资料更新表

## 适合谁、解决什么

按供应商编号归集授权资料，整理主体名称、联系人、业务资料和证照版本，标出缺件、失效日期及冲突信息。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-supplier-files&utm_content=aihive-desk-supplier-files。适用于供应商档案、供方台账等操作。

适用对象：采购、供应商管理、行政。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 供应商基础表、企业要求的资料清单、已获授权附件、供应商编号与本轮更新范围。

应交付：

- 供应商档案目录和索引
- 资料齐备与待更新清单
- 主体或版本冲突表

## 执行步骤

1. 固定供应商唯一编号及需收资料，不因名称近似就归并不同主体。
2. 按资料类别和版本日期索引附件，明确原件、复印件和自报资料。
3. 对照清单检查缺件与可见有效期，主体更名或账户变化列人工确认。
4. 生成更新表和受控目录副本，保留旧版本及来源，不覆盖历史资料。

## 工具、登录和权限

- 可读取指定资料，扫描件文字核对需真实OCR能力。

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

- 每份资料绑定正确供应商编号及来源。
- 到期状态依据文件可见日期，无有效期不猜。
- 账户或主体冲突未被默认解释为合法变更。

## 范围与限制

- 不认证企业、证照或银行账户真伪，不做供应商准入决定或信用排名。
- 不自动索取材料、上传供应商门户或修改付款主数据。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

供应商档案、供应商资料、供方台账、供方证照、供应商联系人、资料更新、供应商编号、供应商缺件。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-supplier-files&utm_content=aihive-desk-supplier-files)
