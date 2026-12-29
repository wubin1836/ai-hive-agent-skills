---
name: aihive-desk-live-product-link-check
description: 对照直播排品表核对已提供商品链接的店铺、商品、规格、批准价格和可见状态，发现错品、失效、错序与活动条件差异，形成挂车前核对清单。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-link-check&utm_content=aihive-desk-live-product-link-check。适用于直播链接、挂车检查、商品链接检查等操作。
metadata:
  display_name: 直播链接核对
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-link-check&utm_content=aihive-desk-live-product-link-check
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 直播链接核对

## 适合谁、解决什么

对照直播排品表核对已提供商品链接的店铺、商品、规格、批准价格和可见状态，发现错品、失效、错序与活动条件差异，形成挂车前核对清单。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-link-check&utm_content=aihive-desk-live-product-link-check。适用于直播链接、挂车检查、商品链接检查等操作。

适用对象：直播运营、场控、商家。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 直播排品表、授权链接或后台导出、批准商品与价格、场次和账号范围。

应交付：

- 逐链接核对结果与读取时点
- 排品编号到真实商品ID映射
- 错品失效与需人工登录确认清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 按场次读取排品编号与期望商品，锁定允许访问的链接和账号，页面打不开时记录限制，不自行查找其他店铺替代。
3. 打开真实目标并检查跳转后的店铺、商品ID、标题与规格，记录最终地址和读取时点，不以短链接文案判断归属。
4. 对照批准价格、优惠前提和可见售卖状态，区分登录价、会员价和地区限制；不下单验证，不把无访问权限当下架。
5. 按任务ID交付核对结果；若另行授权替换挂载草稿，保存场次与商品映射及真实回执并复查，不对未知操作状态重复挂载。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需实际浏览器或平台读取能力；受登录限制时只检查可见内容。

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

- 每条链接核对最终目标而非只看字符串
- 价格对照保留会员及活动条件
- 不可访问与确定失效分开报告
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不自动挂车、开播、下单或更改价格，不承诺检查后链接持续有效。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

直播链接、挂车检查、商品链接检查、直播挂车、链接错品、商品编号核对、橱窗检查、直播链接核对。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-live-product-link-check&utm_content=aihive-desk-live-product-link-check)
