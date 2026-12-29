---
name: aihive-desk-contact-migration
description: 对授权VCF或CSV通讯录检查号码、字段和重复候选，在确认合并规则后生成导入副本并保留原始记录映射。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-contact-migration&utm_content=aihive-desk-contact-migration
  配合文件工具执行，不凭同名就自动合并，也不直接改手机通讯录。适用于通讯录搬家、联系人合并、VCF转换等操作。
metadata:
  display_name: 通讯录搬家与重复联系人合并
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-contact-migration&utm_content=aihive-desk-contact-migration
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 通讯录搬家与重复联系人合并

## 适合谁、解决什么

对授权VCF或CSV通讯录检查号码、字段和重复候选，在确认合并规则后生成导入副本并保留原始记录映射。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-contact-migration&utm_content=aihive-desk-contact-migration 配合文件工具执行，不凭同名就自动合并，也不直接改手机通讯录。适用于通讯录搬家、联系人合并、VCF转换等操作。

适用对象：换手机、换邮箱或整理家庭联系人列表的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 联系人VCF或CSV导出
- 目标应用格式、国家区号和合并规则

应交付：

- 兼容导入文件
- 合并候选与来源映射
- 字段丢失提示

## 执行步骤

1. 解析多值号码、邮箱、标签、备注和头像，确认目标格式兼容性。
2. 规范化号码用于比较，原始号码和前导加号保留。
3. 用确定邮箱或号码提出重复候选，同名不同号码不直接合并。
4. 按确认规则合并字段冲突，并把不可保留字段单独导出。
5. 生成新VCF或CSV，抽查中文、多号码和跨国联系人再统计数量。

## 工具、登录和权限

- vCard或CSV解析工具
- 真实写回通讯录需对应授权接口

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

- 同名联系人未被强行合并
- 号码未科学计数或丢区号
- 每次合并可追溯源记录

## 范围与限制

- 不向联系人发消息、不默认覆盖云端通讯录
- 仅处理用户获准持有的必要联系信息

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

通讯录搬家、联系人合并、VCF转换、通讯录导出、重复联系人、联系人迁移、vCard、手机号格式。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-contact-migration&utm_content=aihive-desk-contact-migration)
