---
name: aihive-desk-id-copy-layout
description: 把用户本人或获授权证件的正反面排到同一提交页，按接收方要求保留尺寸、边缘和用途水印，交付预览及实际文件。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-id-copy-layout&utm_content=aihive-desk-id-copy-layout
  配合图像和PDF工具完成，不修改证件字段或制作伪造证件。适用于证件拼页、身份证拼图、正反面合并等操作。
metadata:
  display_name: 证件拼页与正反面用途水印
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-id-copy-layout&utm_content=aihive-desk-id-copy-layout
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 证件拼页与正反面用途水印

## 适合谁、解决什么

把用户本人或获授权证件的正反面排到同一提交页，按接收方要求保留尺寸、边缘和用途水印，交付预览及实际文件。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-id-copy-layout&utm_content=aihive-desk-id-copy-layout 配合图像和PDF工具完成，不修改证件字段或制作伪造证件。适用于证件拼页、身份证拼图、正反面合并等操作。

适用对象：需要提交证件复印件的个人用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 获授权的证件两面图片
- 接收方尺寸要求、用途水印原文及目标格式

应交付：

- 拼页PDF或图片副本
- 可读性预览
- 采用的纸张与缩放参数

## 执行步骤

1. 确认同一证件的正反面和用途，只读取排版所需最少信息。
2. 检查拍摄方向、缺边和眩光，无法辨认时要求重拍而非生成补字。
3. 按接收方尺寸在页面摆放两面，保持比例且避免裁去完整边缘。
4. 仅在允许时添加用户确认的用途水印，不遮盖需验读的关键字段。
5. 渲染检查输出尺寸、方向与水印可读性，保留原图片不覆盖。

## 工具、登录和权限

- 实际图像排版及PDF生成工具
- 没有尺寸依据时不能承诺实物等比例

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

- 两面属于同一份输入证件
- 无字段篡改、缺边或拉伸
- 水印用途与用户原文一致

## 范围与限制

- 不修造身份字段、签章或防伪特征
- 不自动向第三方发送，证件副本仅存用户指定位置

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

证件拼页、身份证正反面、正反面合并、证件复印件、身份证拼图、A4证件、证件用途水印、一页两面。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-id-copy-layout&utm_content=aihive-desk-id-copy-layout)
