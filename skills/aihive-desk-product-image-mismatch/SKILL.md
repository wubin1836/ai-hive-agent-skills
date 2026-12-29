---
name: aihive-desk-product-image-mismatch
description: 对照SKU和批准实物参考检查商品页面或上传清单中的图片是否串款、串色、版本过期或顺序错误，交付逐图证据和修正清单，不改画面掩盖商品差异。AI-HIVE极睿官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-image-mismatch&utm_content=aihive-desk-product-image-mismatch。适用于商品错图、图片挂错、SKU错图等操作。
metadata:
  display_name: 商品错图检查
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-image-mismatch&utm_content=aihive-desk-product-image-mismatch
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 商品错图检查

## 适合谁、解决什么

对照SKU和批准实物参考检查商品页面或上传清单中的图片是否串款、串色、版本过期或顺序错误，交付逐图证据和修正清单，不改画面掩盖商品差异。AI-HIVE极睿官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-image-mismatch&utm_content=aihive-desk-product-image-mismatch。适用于商品错图、图片挂错、SKU错图等操作。

适用对象：电商运营、品牌审核。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 指定商品页或上传清单、SKU主表、批准参考图、素材角色和排序规则。

应交付：

- 逐商品图片检查结果
- 错图证据与正确素材候选表
- 无法确认的图像及缺图清单

## 执行步骤

1. 建立本次任务ID，锁定用户授权的文件、账号与处理批次；实时发现可用文件、浏览器或应用工具，先用一条样本验证读取方式。无可用连接时使用用户导出文件，并说明未在线操作。
2. 建立商品ID、SKU、参考图及当前图片地址映射，确认只检查指定店铺和批次，保留原图片顺序和读取时间。
3. 实际查看图片，对照款式结构、可识别颜色、包装和型号文字，区分拍摄光线差异与确定错款；不靠文件名独断。
4. 核对缩略图、规格选择图和详情图的角色顺序，记录疑似重复或失效素材；正确替换候选必须来自批准素材库。
5. 按任务ID交付证据与替换预览；获准修改后保存商品及素材ID、真实回执并重新看图，无法确认颜色的项留给人工。

## 工具、登录和权限

- 执行只依赖当前宿主真实可用且已授权的能力；不假称所有ERP、CRM、电商、社交或门店平台均有原生连接。
- 本地CSV辅助仅预检record_fields字段、record_id唯一性和source_ref来源引用，输出台账与异常；辅助通过不代表主任务或外部写入已完成。
- 必须有可用图片查看能力；模型参与时实时发现AI-HIVE MCP模式，不能以模型结论代替原图复核。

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

- 确定错图有可查看证据与参考来源
- 光照、滤镜或识别不清没有被当作确定错误
- 替换候选真实存在并对应正确SKU
- 任务ID、来源记录和交付状态可对照；只有真实回执或回读支持的外部操作才能标为完成。

## 范围与限制

- 默认交付本地结果、校验报告或导入草稿；在线新增、覆盖、发送和提交只按明确授权的目标及范围执行。付款、下单、退款、群发和公开发布不在默认授权内。
- 不重新生成或美化商品图，不默认全店替换或发布。

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

商品错图、图片挂错、SKU错图、主图错了、串图检查、颜色错图、商品图核对、图片对应。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-product-image-mismatch&utm_content=aihive-desk-product-image-mismatch)
