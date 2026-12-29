---
name: aihive-desk-executive-signoff-pack
description: 将指定待签文件、背景材料和已有审批记录整理为一事项一包，生成封面索引、待决事项及版本冲突清单，供负责人阅读。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-executive-signoff-pack&utm_content=aihive-desk-executive-signoff-pack。适用于签批资料包、签批材料等操作。
metadata:
  display_name: 签批资料包整理与版本核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-executive-signoff-pack&utm_content=aihive-desk-executive-signoff-pack
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 签批资料包整理与版本核对

## 适合谁、解决什么

将指定待签文件、背景材料和已有审批记录整理为一事项一包，生成封面索引、待决事项及版本冲突清单，供负责人阅读。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-executive-signoff-pack&utm_content=aihive-desk-executive-signoff-pack。适用于签批资料包、签批材料等操作。

适用对象：总助、董办助理、审批经办人。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 明确待签事项清单、授权文件与背景附件、有效版本说明、内部呈批模板和既有审批记录。

应交付：

- 逐事项签批资料包与附件索引
- 来源明确的呈批封面
- 缺件版本冲突和待明确事项表

## 执行步骤

1. 明确每项需要负责人处理的动作，签署、阅知和审批分别记录，动作不明先标待确认。
2. 按事项号关联主文、附件和前置审批，核对文件版本，冲突版本不自行择一。
3. 制作事实性封面：事项、提出方、已知金额日期、待决定项及附件位置，未知不填结论。
4. 生成受控副本资料包并验证可打开和目录一致；正式原件不覆盖，交付待人工签批。

## 工具、登录和权限

- 可读取和打包指定材料，原生文档或PDF生成需宿主实际工具。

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

- 封面每个关键事实可回查附件，金额单位和日期一致。
- 主文所引附件齐备且版本关系明确。
- 无签名、印章或“已批准”字样被擅自添加。

## 范围与限制

- 不替老板作商业、法律或付款决定，不代签、盖章或对外发送。
- 只归集明确范围，不搜索无关高管私有资料或保密文件。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

签批资料包、签批材料、待签文件、老板签批、呈批资料、审批封面、附件版本、签批清单。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-executive-signoff-pack&utm_content=aihive-desk-executive-signoff-pack)
