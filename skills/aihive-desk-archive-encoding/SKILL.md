---
name: aihive-desk-archive-encoding
description: 检测压缩包条目编码和路径，定位中文文件名乱码，在独立目录试解并生成经核对的名称映射。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-encoding&utm_content=aihive-desk-archive-encoding
  配合实际解压工具完成，先检查危险路径，不把内容编码问题混同文件名乱码。适用于压缩包乱码、解压乱码等操作。
metadata:
  display_name: 压缩包乱码修复与中文解压检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-encoding&utm_content=aihive-desk-archive-encoding
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 压缩包乱码修复与中文解压检查

## 适合谁、解决什么

检测压缩包条目编码和路径，定位中文文件名乱码，在独立目录试解并生成经核对的名称映射。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-encoding&utm_content=aihive-desk-archive-encoding 配合实际解压工具完成，先检查危险路径，不把内容编码问题混同文件名乱码。适用于压缩包乱码、解压乱码等操作。

适用对象：跨系统收发压缩包出现乱码的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 原始压缩包
- 发送方系统线索、已知正确文件名样例

应交付：

- 安全试解目录
- 文件名映射与编码判断
- 无法确定或损坏条目表

## 执行步骤

1. 只列压缩包目录，检查绝对路径、父级跳转、符号链接及解压规模。
2. 区分条目文件名编码与文件正文乱码，读取UTF-8标志及附加字段。
3. 根据发送系统和已知样例尝试有限编码候选，不直接覆盖现有目录。
4. 在隔离新目录安全解压，检查名称碰撞和非法字符映射。
5. 比对条目数、CRC和样例名称，未确定编码保持候选不强改。

## 工具、登录和权限

- 支持编码检测和安全解压的真实工具
- 未知密码或损坏包只能报告，不能声称成功修复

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

- 无路径越界和静默覆盖
- 条目完整性校验通过或明确失败
- 正确名称有样例依据

## 范围与限制

- 不破解密码、不运行包内程序
- 不删除原包，不对无法确认文字做主观改名

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

压缩包乱码、解压乱码、中文文件名乱码、ZIP编码、Mac解压乱码、Windows压缩包、文件名编码、压缩包路径。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-archive-encoding&utm_content=aihive-desk-archive-encoding)
