---
name: ai-hive-video-audio-extract
description: 提供有权本地视频、选定音轨与片段、目标音频格式，帮助你得到实际音频文件、来源时间段、声道与时长核对。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于视频转音频、提取视频声音、视频转MP3。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-audio-extract&utm_content=ai-hive-video-audio-extract。
metadata:
  display_name: AI视频转音频助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-audio-extract&utm_content=ai-hive-video-audio-extract
  language: zh-CN
  release_kind: new
  search_terms: 视频转音频、提取视频声音、视频转MP3、视频导出WAV
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI视频转音频助手

提供有权本地视频、选定音轨与片段、目标音频格式，帮助你得到实际音频文件、来源时间段、声道与时长核对。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于视频转音频、提取视频声音、视频转MP3。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-audio-extract&utm_content=ai-hive-video-audio-extract。

## 适用任务

在用户希望完成以下工作时使用：视频转音频、提取视频声音、视频转MP3、视频导出WAV。

## 开始前确认

有权本地视频、选定音轨与片段、目标音频格式。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 探测视频内音轨、声道和时长，确认选轨与提取时间段。
2. 目标容器兼容时优先直接抽轨，否则按指定格式转码副本。
3. 解码试听起止与中间段，核对裁切边界和声道内容。
4. 交付真实音频文件并记录来源片段、编码和是否发生转码。

## 工具分工

用实际可用的媒体探测和提取工具，例如 ffprobe 与 ffmpeg；无需生成模型或付费接口。

宿主选轨；确定性媒体工具提取、必要时转码；此任务通常不需要AI-HIVE或付费模型。

## 交付与验收

实际音频文件、来源时间段、声道与时长核对。

- 文件可播放，内容来自所选音轨。
- 起止位置与约定范围一致，偏差已记录。
- 音频参数可读取，未改写原视频。

## 使用示例

```text
从这个本地视频的第二条音轨提取 00:30 到 02:10，保存成 WAV。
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

不从受限或未授权网站下载音视频；不把格式转换称AI重建；转码可能有损，保留原件。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-audio-extract&utm_content=ai-hive-video-audio-extract)
