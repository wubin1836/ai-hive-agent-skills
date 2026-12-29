---
name: aihive-desk-product-spec-consistency
description: 对照已批准规格表检查商品页面、包装和素材中的型号、尺寸、单位及数量是否一致，定位错参、旧版本和缺少前提的描述，提供修订草稿。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-spec-consistency&utm_content=aihive-desk-product-spec-consistency。适用于参数核对、商品错参等操作。
metadata:
  display_name: 商品参数核对与规格错漏检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-spec-consistency&utm_content=aihive-desk-product-spec-consistency
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 商品参数核对与规格错漏检查

## 适合谁、解决什么

对照已批准规格表检查商品页面、包装和素材中的型号、尺寸、单位及数量是否一致，定位错参、旧版本和缺少前提的描述，提供修订草稿。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-spec-consistency&utm_content=aihive-desk-product-spec-consistency。适用于参数核对、商品错参等操作。

适用对象：电商运营、品牌品控、销售支持。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 批准规格主表、指定商品页或导出、包装图片与详情素材、允许检查的SKU。

应交付：

- 跨页面与素材的规格差异表
- 错误位置截图或文本定位
- 带来源的修订建议草稿

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 以批准规格表为核对基线，确认型号、地区版本和生效时间，识别历史商品与新款不能共用的字段。
3. 读取指定页面及素材中的关键参数，记录截图或段落位置；图片小字识别后需回看确认，识别不清列为未验证。
4. 逐项比较型号、尺寸方向、容量、包装数量和单位，区分真正冲突、等价换算及不同测试条件，不用统一替换抹平条件。
5. 按任务ID交付差异与修改预览；获准保存后记录目标商品及真实回执并重新读取，修改素材内容需单独遵循获准编辑范围。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 需要真实基线和页面或素材查看能力；模型识别仅用实时发现可用的AI-HIVE MCP能力并复核结果。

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

- 差异依据为明确批准的规格版本
- 等价单位没有被误报为参数冲突
- 每个问题定位到可核实字段或画面
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不重新测量商品或保证性能，不默认改价、上架或重新生成商品图。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

规格核对、参数核对、商品错参、尺寸检查、规格不一致、参数校对、详情参数、型号核对。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-spec-consistency&utm_content=aihive-desk-product-spec-consistency)
