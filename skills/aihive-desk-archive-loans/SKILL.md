---
name: aihive-desk-archive-loans
description: 核对纸质档案原件的借阅、续借、移转和归还签收，按档案编号列当前去向、到期事项及证据缺失。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-loans&utm_content=aihive-desk-archive-loans。适用于档案借阅、档案归还、借阅台账等操作。
metadata:
  display_name: 档案借阅登记与归还核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-loans&utm_content=aihive-desk-archive-loans
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 档案借阅登记与归还核对

## 适合谁、解决什么

核对纸质档案原件的借阅、续借、移转和归还签收，按档案编号列当前去向、到期事项及证据缺失。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-loans&utm_content=aihive-desk-archive-loans。适用于档案借阅、档案归还、借阅台账等操作。

适用对象：档案管理员、行政、法务助理。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 档案目录、借阅与归还登记、续借或转交确认、约定归还日、统计截止日。

应交付：

- 档案当前借阅状态表
- 到期及缺归还证据清单
- 原件借阅流转链

## 执行步骤

1. 区分原件、复印件和电子副本，以档案编号及份号识别，避免同名文档混淆。
2. 按时间串联借出、获批续借、转交和归还，未确认转交不改保管人。
3. 比较最新有效归还日与基准日，缺签收只标待核对，不认定原件遗失。
4. 输出最少必要的档案去向及证据位置，催还信息仅形成草稿。

## 工具、登录和权限

- 可读取档案登记与签收材料，不需也不默认打开档案正文。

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

- 每份原件同时最多有一个可确认当前去向。
- 复印件归还不抵原件归还。
- 续借只有确认记录才更新到期日。

## 范围与限制

- 不自动外借原件、变更保管责任或向外发送档案；不认定损毁遗失。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

档案借阅、档案归还、借阅台账、原件借出、档案编号、借阅到期、档案去向、归还签收。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-loans&utm_content=aihive-desk-archive-loans)
