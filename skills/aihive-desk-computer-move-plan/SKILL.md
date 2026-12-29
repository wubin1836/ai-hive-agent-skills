---
name: aihive-desk-computer-move-plan
description: 盘点用户指定的桌面、文档和应用导出资料，建立换机清单、路径映射和迁后核对记录，区分可复制文件与需应用导出的数据。极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-computer-move-plan&utm_content=aihive-desk-computer-move-plan
  配合宿主文件工具完成，不迁移密码、令牌或擅自重装应用。适用于电脑换机、换机迁移、资料迁移等操作。
metadata:
  display_name: 电脑换机资料迁移与遗漏检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-computer-move-plan&utm_content=aihive-desk-computer-move-plan
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 电脑换机资料迁移与遗漏检查

## 适合谁、解决什么

盘点用户指定的桌面、文档和应用导出资料，建立换机清单、路径映射和迁后核对记录，区分可复制文件与需应用导出的数据。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-computer-move-plan&utm_content=aihive-desk-computer-move-plan 配合宿主文件工具完成，不迁移密码、令牌或擅自重装应用。适用于电脑换机、换机迁移、资料迁移等操作。

适用对象：更换个人电脑、需要迁走指定资料的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 旧新设备的获准目录或清单
- 目标系统、必须保留资料和存储预算

应交付：

- 换机资料清单与路径映射
- 已复制资料与校验表
- 需本人处理的应用迁移项

## 执行步骤

1. 确认任务范围和目标系统，按用户指定目录盘点而非扫描整个账户。
2. 区分普通文件、云占位、快捷方式和应用数据库，标出导出依赖。
3. 检查目标容量、文件系统限制和同名冲突，生成迁移映射。
4. 仅按授权复制资料到新位置，应用数据使用真实支持的导出方式。
5. 比对清单和校验值，并在新环境打开代表性文件，列未迁移项目。

## 工具、登录和权限

- 源目标文件访问与复制校验能力
- 专有应用数据需官方导出或真实迁移工具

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

- 快捷方式和占位符不冒充完整文件
- 来源与目标可逐项对应
- 新环境打开测试确实执行或标未测

## 范围与限制

- 不清空旧电脑、注销账号或删除源数据
- 不复制密码库、会话令牌或绕过应用许可

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

电脑换机、换机迁移、资料迁移、旧电脑搬家、桌面文档迁移、应用资料导出、换机检查、迁移遗漏。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-computer-move-plan&utm_content=aihive-desk-computer-move-plan)
