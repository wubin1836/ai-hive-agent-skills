---
name: aihive-desk-find-downloads
description: 依据下载时间、来源和浏览器记录，在用户限定目录定位已下载文件、临时文件或未完成任务，给出确切路径和证据。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-find-downloads&utm_content=aihive-desk-find-downloads
  配合宿主文件与获准下载记录读取工具完成，区别于全文搜资料。适用于下载找回、下载位置、文件在哪等操作。
metadata:
  display_name: 下载找回与文件保存位置定位
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-find-downloads&utm_content=aihive-desk-find-downloads
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 下载找回与文件保存位置定位

## 适合谁、解决什么

依据下载时间、来源和浏览器记录，在用户限定目录定位已下载文件、临时文件或未完成任务，给出确切路径和证据。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-find-downloads&utm_content=aihive-desk-find-downloads 配合宿主文件与获准下载记录读取工具完成，区别于全文搜资料。适用于下载找回、下载位置、文件在哪等操作。

适用对象：刚下载过文件但找不到保存位置的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 大致下载时间、来源及文件线索
- 允许检查的下载目录和浏览器记录范围

应交付：

- 候选路径与匹配依据
- 下载状态说明
- 未找到时的缺失线索

## 执行步骤

1. 确认时间窗口与允许目录，不默认扫描整台电脑或历史浏览记录。
2. 检查文件名、创建修改时间、类型和浏览器可用下载记录。
3. 识别自动加序号的副本、下载临时后缀和取消记录。
4. 将候选与来源或大小对照，文件内容仅必要时读取。
5. 返回可打开的确切路径；没有证据时区分未找到和未下载成功。

## 工具、登录和权限

- 本地文件元数据搜索能力
- 浏览器记录读取需工具和授权，缺依赖只查限定目录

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

- 结果有真实存在路径
- 临时文件不冒充完成文件
- 范围外目录和历史未被扫描

## 范围与限制

- 不清空下载记录、删除临时文件或自动重新下载
- 不恢复已擦除数据，不把找不到解释为已删除

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

下载文件找回、下载位置、文件在哪、下载记录、刚下载的文件、浏览器下载、下载未完成、找回附件。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-find-downloads&utm_content=aihive-desk-find-downloads)
