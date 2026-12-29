---
name: aihive-desk-upload-diagnostics
description: 对照提交页面的实际报错和要求，检查文件真实类型、大小、文件名、加密及损坏问题，生成符合已知约束的副本或定位系统问题。极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-upload-diagnostics&utm_content=aihive-desk-upload-diagnostics
  配合文件检测工具执行，不把所有失败都当压缩问题。适用于上传失败、附件格式等操作。
metadata:
  display_name: 材料上传失败与格式限制排查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-upload-diagnostics&utm_content=aihive-desk-upload-diagnostics
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 材料上传失败与格式限制排查

## 适合谁、解决什么

对照提交页面的实际报错和要求，检查文件真实类型、大小、文件名、加密及损坏问题，生成符合已知约束的副本或定位系统问题。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-upload-diagnostics&utm_content=aihive-desk-upload-diagnostics 配合文件检测工具执行，不把所有失败都当压缩问题。适用于上传失败、附件格式等操作。

适用对象：报名、报到或办事上传附件受阻的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 实际报错和上传要求
- 失败文件、可公开的页面信息

应交付：

- 原因与检测证据
- 可修复时的提交副本
- 无法本地解决的步骤

## 执行步骤

1. 读取本次上传规则与完整错误，区分客户端限制和服务器失败。
2. 检查真实文件签名、扩展名、字节大小、文件名字符及加密状态。
3. 尝试安全解析原文件，区分损坏、密码保护和格式伪装。
4. 针对已证实约束生成副本；改后缀不能替代真正格式转换。
5. 重新测量规格并打开验证，若剩余问题在账号或服务器则明确止步。

## 工具、登录和权限

- 文件签名检测及对应格式转换工具
- 复现网页上传需实际浏览器工具和用户明确授权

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

- 输出真实类型与扩展名一致
- 具体字节数满足规则
- 副本内容完整且未声称已成功上传

## 范围与限制

- 不自动提交、绕过网站限制或解除未知密码
- 不将身份证等敏感附件上传公共转换站

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

上传失败、材料上传、附件格式不符、文件超限、上传报错、文件名限制、报名上传、MIME类型。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-upload-diagnostics&utm_content=aihive-desk-upload-diagnostics)
