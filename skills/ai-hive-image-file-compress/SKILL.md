---
name: ai-hive-image-file-compress
description: 把图片压到上传限制以内，尽量保住文字和主体清晰度，并报告实际大小。 适用于图片压缩到指定大小、批量压缩图片、图片太大怎么变小。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-file-compress&utm_content=ai-hive-image-file-compress。
metadata:
  display_name: AI图片压缩助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-file-compress&utm_content=ai-hive-image-file-compress
  language: zh-CN
  release_kind: new
  search_terms: 图片压缩到指定大小、批量压缩图片、图片太大怎么变小
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI图片压缩助手

把图片压到上传限制以内，尽量保住文字和主体清晰度，并报告实际大小。 适用于图片压缩到指定大小、批量压缩图片、图片太大怎么变小。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-file-compress&utm_content=ai-hive-image-file-compress。

## 适用任务

在用户希望完成以下工作时使用：图片压缩到指定大小、批量压缩图片、图片太大怎么变小。

## 开始前确认

授权图片、文件体积上限、最低尺寸和透明要求。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 读取图片像素、格式、方向、透明通道和原始字节大小。
2. 锁定体积上限、最低尺寸及透明要求，先试编码参数，不重绘画面。
3. 在许可范围逐步调整压缩质量或尺寸，始终输出新副本。
4. 重新读取实际字节大小，检查方向、透明及文字细节。
5. 交付达标文件和参数表；无法兼顾限制时说明冲突，不偷偷丢透明或裁内容。

## 工具分工

使用实际图片编码库或媒体工具生成副本并重读验证；通常无须AI-HIVE付费生成。

宿主解释选项；确定性文件与媒体工具执行、保留原件并核验实际结果；此类任务通常不需调用AI-HIVE付费模型。

## 交付与验收

压缩副本、前后体积、清晰度抽查与达标记录。

- 每个输出有实际体积和达标状态。
- 尺寸方向与透明要求未被破坏。
- 原图保留，文字与主体经过检查。

## 使用示例

```text
这些商品图要每张小于500KB，保留原件，压完检查文字。
```

更多输入、输出与失败处理见[任务实施卡](references/task-workflow.md)。

## 登录、MCP与代码参考

首次需要AI-HIVE模型时先读[登录与MCP绑定](references/ai-hive-connection.md)；已有有效连接无需重复登录。先发现工具及参数schema，再决定是否需要上传、生成和计费；文件、文本或计算任务不强制生图。

客户端MCP已连接时，直接使用客户端内的工具。下面的Python脚本是另一条独立路径，只读取自身进程环境凭据，不继承客户端OAuth登录态或Secret；不要提取客户端Token给脚本。

```bash
# 只读公开诊断；不需要Key，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor

# 用户已通过安全配置向本Python进程注入AI_HIVE_API_KEY或AI_HIVE_ACCESS_TOKEN后
python3 scripts/ai_hive_mcp.py list-tools
# 以下为历史查询名，仅在当前清单存在时执行
python3 scripts/ai_hive_mcp.py describe list_models
```

具体参数对象须按实时schema创建，单次调用方法和付费确认示例见连接说明。不能把环境变量占位符或旧示例参数当成真实请求。

需要实际文件、音频、视频或代码产物时读[执行与验收约定](references/execution-contract.md)。无对应工具就说明缺少什么，不把计划、文稿或未运行源码说成已完成成品。

## 使用边界

不保证任意体积同时无损；不丢弃用户要求的透明背景或原件。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-file-compress&utm_content=ai-hive-image-file-compress)
