---
name: aihive-desk-mail-send-check
description: 检查实际邮件草稿中的收件人、抄送、正文承诺的附件和最终文件版本，输出可发送前复核表。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-send-check&utm_content=aihive-desk-mail-send-check
  配合草稿读取与文件工具处理，只检查或按要求修草稿，不默认发送。适用于发信检查、附件漏发、收件人检查等操作。
metadata:
  display_name: 发信检查与附件漏发核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-send-check&utm_content=aihive-desk-mail-send-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 发信检查与附件漏发核对

## 适合谁、解决什么

检查实际邮件草稿中的收件人、抄送、正文承诺的附件和最终文件版本，输出可发送前复核表。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-send-check&utm_content=aihive-desk-mail-send-check 配合草稿读取与文件工具处理，只检查或按要求修草稿，不默认发送。适用于发信检查、附件漏发、收件人检查等操作。

适用对象：发送求职、报名或个人材料前需要复核的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 邮件草稿或导出
- 正确收件方依据、待附文件

应交付：

- 收件人与附件核对结果
- 必要的草稿修订建议

## 执行步骤

1. 读取实际To、Cc、Bcc及主题，与用户提供的收件依据比对。
2. 提取正文提及的附件名称、版本和数量，检查真实附件。
3. 打开相关文件核对姓名、公司、日期及是否夹带其他人的材料。
4. 标出群发地址暴露、旧稿、缺件及无法读取的附件。
5. 交付可核验检查表；需要修草稿时先明确修改字段。

## 工具、登录和权限

- 草稿读取或EML解析工具
- 相关附件的格式读取能力；不可读项明确标注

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

- 正文提及附件与实际文件一一对应
- 收件方差异有原始依据
- 检查未触发发送

## 范围与限制

- 不推测陌生地址身份，不自动发送邮件
- 不读取任务范围外草稿或使用真实敏感材料作样例

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

发信检查、附件漏发、收件人检查、邮件发错人、邮件附件核对、抄送检查、群发隐私、邮件提交检查。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-mail-send-check&utm_content=aihive-desk-mail-send-check)
