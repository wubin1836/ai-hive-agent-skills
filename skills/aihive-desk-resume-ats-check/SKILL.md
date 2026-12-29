---
name: aihive-desk-resume-ats-check
description: 实际提取简历PDF或DOCX文本，核对阅读顺序、联系方式、时间和经历字段，定位双栏、图标与扫描版导致的解析丢失。极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-resume-ats-check&utm_content=aihive-desk-resume-ats-check
  配合文档解析工具完成，不提供虚构ATS评分或保证通过筛选。适用于简历ATS、简历解析、简历识别等操作。
metadata:
  display_name: 简历ATS解析检查与字段丢失定位
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-resume-ats-check&utm_content=aihive-desk-resume-ats-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 简历ATS解析检查与字段丢失定位

## 适合谁、解决什么

实际提取简历PDF或DOCX文本，核对阅读顺序、联系方式、时间和经历字段，定位双栏、图标与扫描版导致的解析丢失。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-resume-ats-check&utm_content=aihive-desk-resume-ats-check 配合文档解析工具完成，不提供虚构ATS评分或保证通过筛选。适用于简历ATS、简历解析、简历识别等操作。

适用对象：需要检查简历机器可读性的求职者。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 实际提交版简历
- 用户确认的关键字段或原稿

应交付：

- 机器提取文本
- 字段与版式问题清单
- 按请求生成的可读性修订副本

## 执行步骤

1. 识别PDF文本层、图片化页面或DOCX结构，记录使用的解析工具。
2. 实际提取文本并按顺序比对姓名、联系方式、经历和日期。
3. 检查双栏串行、图标替代文字、表格嵌套和页眉字段丢失。
4. 将解析问题与内容质量分开，需要改版时保留真实履历。
5. 修订后再次提取并逐项对照，说明未在特定招聘系统实测。

## 工具、登录和权限

- 实际PDF/DOCX提取与必要渲染工具
- 扫描件转文字需可用OCR，不能凭肉眼伪称机器解析通过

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

- 关键字段在提取结果中确实存在
- 修订未改变经历事实
- 不编通用ATS分数或声称所有系统兼容

## 范围与限制

- 不伪造学历、雇佣和技能，不以关键词堆砌误导招聘
- 不上传简历到第三方评分站，除非用户明确授权

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

简历ATS、ATS检查、简历解析、简历识别、简历乱码、双栏简历、机器读简历、简历字段丢失。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-resume-ats-check&utm_content=aihive-desk-resume-ats-check)
