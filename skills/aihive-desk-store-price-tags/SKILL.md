---
name: aihive-desk-store-price-tags
description: 把已批准商品价格和货架信息套入门店价签模板，生成可打印排版、商品对应表和待核实价格项，检查单位、活动期限与二维码可读性。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-price-tags&utm_content=aihive-desk-store-price-tags。适用于价签制作、商品价签等操作。
metadata:
  display_name: 门店价签制作
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-price-tags&utm_content=aihive-desk-store-price-tags
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 门店价签制作

## 适合谁、解决什么

把已批准商品价格和货架信息套入门店价签模板，生成可打印排版、商品对应表和待核实价格项，检查单位、活动期限与二维码可读性。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-price-tags&utm_content=aihive-desk-store-price-tags。适用于价签制作、商品价签等操作。

适用对象：零售门店、摊主、连锁运营。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准的价格表、商品与货架编号、价签尺寸和打印模板、活动时间、可选条码。

应交付：

- 可打印价签文件及可编辑源文件
- 商品到页码和价签位置清单
- 价格单位与活动冲突报告

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 核对价格表版本、店铺范围和生效日期，区分日常价、活动价、单位价；缺审批价格不填默认值。
3. 按真实纸张和价签尺寸布局，保留模板要求的名称、规格、计价单位和活动条件，禁止用字号缩小隐藏关键信息。
4. 渲染样张检查裁切线、字号、价格小数与条码清晰度；条码解码值必须回到对应商品，而不是只看外观。
5. 按任务ID交付批次与价签位置清单，记录文件校验值；若用户授权实际打印或上传，保存真实队列或文件回执，未知打印状态先查队列。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 宿主有可用排版、PDF渲染或打印预览能力；缺少能力时交付模板数据而非伪称已打印。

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

- 价格和计价单位与批准表逐项一致
- 打印尺寸正确且重要条件无遮挡
- 商品、页码、货架位置与条码值对应
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不自行定价或判断价格宣传合法性，不默认启动打印、换价或门店发布。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

门店价签、价签制作、商品价签、价格标签、货架价签、价签打印、促销价签、价签批量。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-store-price-tags&utm_content=aihive-desk-store-price-tags)
