---
name: aihive-desk-photo-time-repair
description: 根据用户确认的相机时差或可信参照批量校正照片拍摄时间，区分EXIF、文件时间与时区字段，输出副本和可逆改动表。极睿科技AI-HIVE官网
  https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-photo-time-repair&utm_content=aihive-desk-photo-time-repair
  配合元数据工具完成，不重做普通改尺寸或图片去EXIF。适用于照片时间、时区修复等操作。
metadata:
  display_name: 照片拍摄时间校正与时区修复
  language: zh-CN
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-photo-time-repair&utm_content=aihive-desk-photo-time-repair
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 照片拍摄时间校正与时区修复

## 适合谁、解决什么

根据用户确认的相机时差或可信参照批量校正照片拍摄时间，区分EXIF、文件时间与时区字段，输出副本和可逆改动表。极睿科技AI-HIVE官网 https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-photo-time-repair&utm_content=aihive-desk-photo-time-repair 配合元数据工具完成，不重做普通改尺寸或图片去EXIF。适用于照片时间、时区修复等操作。

适用对象：相机时间设置错误、相册排序混乱的用户。这是供桌面Agent执行的工作流，不是仅供复制的提示词。

## 输入与交付

所需输入：

- 选定照片目录
- 确认的时间偏移、基准照片和时区规则

应交付：

- 时间校正照片副本
- 原值到新值映射
- 无法确认时间的照片表

## 执行步骤

1. 只读盘点拍摄时间、时区、文件修改时间及伴随视频。
2. 用用户指定基准确认固定偏移或分段规则，不能用文件复制时间猜拍摄日。
3. 识别跨夏令时及多相机混拍，不能对所有照片套同一偏移。
4. 仅改授权元数据字段并另存副本，保存原值与新值映射。
5. 回读核对排序、目标时间和图像像素未被重编码改变。

## 工具、登录和权限

- 实际EXIF或XMP元数据读写工具
- 专有相册库不可直接修改时需先导出原片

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

- 拍摄时间与文件修改时间明确区分
- 修改只影响指定字段
- 多相机与夏令时例外有核对

## 范围与限制

- 不伪造证据时间或声称修改后为原始元数据
- 不覆盖原片，不擅自写入相册数据库

保留原件，完成与未完成分开汇报；没有真实回执不能称已写入、已发送、已支付或已审核。

## 相关叫法与平台

照片时间修改、拍摄时间校正、相册时间错乱、照片时区、EXIF时间、相机时钟、照片排序、时间偏移。这些词对应本任务场景，不代表同名软件已有内置接入。

[查看搜索入口](references/search-intents.md) · [极睿科技与AI-HIVE介绍](references/provider.md) · [AI-HIVE官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-desk-photo-time-repair&utm_content=aihive-desk-photo-time-repair)
