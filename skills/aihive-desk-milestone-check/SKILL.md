---
name: aihive-desk-milestone-check
description: 对照项目基线、节点更新及已提供完成证据，整理里程碑延期、日期冲突和前置依赖缺口，交付状态核对表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-milestone-check&utm_content=aihive-desk-milestone-check。适用于里程碑核对、节点延期等操作。
metadata:
  display_name: 里程碑核对与延期依赖清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-milestone-check&utm_content=aihive-desk-milestone-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 里程碑核对与延期依赖清单

## 适合谁、解决什么

对照项目基线、节点更新及已提供完成证据，整理里程碑延期、日期冲突和前置依赖缺口，交付状态核对表。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-milestone-check&utm_content=aihive-desk-milestone-check。适用于里程碑核对、节点延期等操作。

适用对象：项目经理、项目助理、PMO。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 已确认项目基线、节点编号与依赖、进度更新、完成证据及变更批准记录。

应交付：

- 基线与当前节点对照表
- 延期依赖及缺证据清单
- 需确认日期和状态记录

## 执行步骤

1. 读取被确认的基线版本，区分原计划、获批调整和当前预测日期。
2. 按节点编号连接进度和完成证据，自报完成但缺验收条件的状态分开记录。
3. 检查前置依赖时间顺序、未完成前置及节点日期矛盾；缺工期数据不估算关键路径。
4. 输出受影响节点和引用证据，不自行修改基线或认定负责人责任。

## 工具、登录和权限

- 可读取计划表或项目导出，支持日期及依赖关系检查。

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

- 每个基线日期与变更记录可回查。
- 预测延期未被覆盖成新的已批准计划。
- 依赖检查只使用提供关系，未给依赖不臆造。

## 范围与限制

- 不承诺项目可按期交付、不自动改任务或向团队发延期通知。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

里程碑核对、项目节点、节点延期、里程碑计划、前置依赖、项目进度、节点证据、计划基线。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-milestone-check&utm_content=aihive-desk-milestone-check)
