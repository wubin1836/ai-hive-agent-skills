---
name: aihive-desk-qualification-collection
description: 把企业授权资质证书整理成主体、类型、编号和有效期台账，标出过期、缺页及主体不符，并建立可用材料索引。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-qualification-collection&utm_content=aihive-desk-qualification-collection。适用于资质归集、资质台账、证书到期等操作。
metadata:
  display_name: 资质归集与证书有效期清单
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-qualification-collection&utm_content=aihive-desk-qualification-collection
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 资质归集与证书有效期清单

## 适合谁、解决什么

把企业授权资质证书整理成主体、类型、编号和有效期台账，标出过期、缺页及主体不符，并建立可用材料索引。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-qualification-collection&utm_content=aihive-desk-qualification-collection。适用于资质归集、资质台账、证书到期等操作。

适用对象：资质管理员、投标专员、行政。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 企业授权证书文件、主体名单、需归集的证书类型、有效期关注窗口及已提供续期材料。

应交付：

- 资质证书台账和文件索引
- 待到期过期及日期不清清单
- 主体不符与版本冲突表

## 执行步骤

1. 按证书可见信息记录主体、证号和类型，旧版、续期回执与正式新证区分。
2. 提取有效起止日期和适用范围原文，扫描不清项保留待校，不猜续期状态。
3. 按主体和证书编号核对重复版本，集团不同主体的证书不互相替代。
4. 按指定基准日生成到期窗口及受控材料目录，记录来源页码。

## 工具、登录和权限

- 可读取文件与实际OCR能力；只能处理获准企业证书范围。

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

- 日期与主体字段可回查证书页，OCR不清未自动补全。
- 续期受理回执不等同新证已生效。
- 证书归档不当作真实性或资质适用认证。

## 范围与限制

- 不伪造、修改证书，不保证资质合法有效或适用于投标项目。
- 不自动提交续期申请；人员证书仅用授权必要信息，不推断敏感属性。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

资质归集、资质台账、证书到期、资质证书、证照目录、有效期核对、资质材料、证书版本。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-qualification-collection&utm_content=aihive-desk-qualification-collection)
