---
name: aihive-desk-bookmark-cleanup
description: 整理真实浏览器书签导出，保留文件夹关系，区分同址重复与名称相似，按授权检查链接可访问性并生成可导入副本。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bookmark-cleanup&utm_content=aihive-desk-bookmark-cleanup
  配合文件和浏览工具完成，不直接重写浏览器配置。适用于书签整理等操作。
metadata:
  display_name: 浏览器书签整理与失效链接检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bookmark-cleanup&utm_content=aihive-desk-bookmark-cleanup
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 浏览器书签整理与失效链接检查

## 适合谁、解决什么

整理真实浏览器书签导出，保留文件夹关系，区分同址重复与名称相似，按授权检查链接可访问性并生成可导入副本。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bookmark-cleanup&utm_content=aihive-desk-bookmark-cleanup 配合文件和浏览工具完成，不直接重写浏览器配置。适用于书签整理等操作。

适用对象：积累大量网页收藏并准备换浏览器的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 浏览器书签HTML导出
- 分类偏好、是否允许访问链接

应交付：

- 整理后的书签HTML副本
- 重复和失效候选表
- 原目录映射

## 执行步骤

1. 解析书签与目录，保留原始URL、标题及可用添加时间。
2. 按规范化URL识别候选，保留可能影响内容的查询参数。
3. 结合真实标题和现有目录归组，无法确认的书签放待分类区。
4. 仅经授权检查链接，区分404、需登录、超时及反爬阻断。
5. 生成兼容书签HTML并回读核对条目数与目录层级。

## 工具、登录和权限

- 书签HTML解析与导出能力
- 访问性检查需网络工具，无工具时仅做离线整理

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

- 原URL可回查且无误删参数
- 登录和超时不冒称永久失效
- 导出文件可再次解析

## 范围与限制

- 不访问隐私或内网链接，除非用户明确纳入
- 不直接删改浏览器收藏，不上传整份私人书签

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

书签整理、浏览器收藏夹、书签导出、书签去重、失效书签、收藏夹搬家、HTML书签、网页收藏。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-bookmark-cleanup&utm_content=aihive-desk-bookmark-cleanup)
