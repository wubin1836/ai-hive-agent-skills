---
name: ai-hive-audio-denoise
description: 提供有权原始录音、噪声问题、用于收听还是再次剪辑，帮助你得到保守降噪音频、原声对照短样、处理参数与失真说明。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于AI音频降噪、录音去噪音、人声变清晰。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-audio-denoise&utm_content=ai-hive-audio-denoise。
metadata:
  display_name: AI音频降噪助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-audio-denoise&utm_content=ai-hive-audio-denoise
  language: zh-CN
  release_kind: new
  search_terms: AI音频降噪、录音去噪音、人声变清晰、去除录音底噪
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI音频降噪助手

提供有权原始录音、噪声问题、用于收听还是再次剪辑，帮助你得到保守降噪音频、原声对照短样、处理参数与失真说明。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于AI音频降噪、录音去噪音、人声变清晰。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-audio-denoise&utm_content=ai-hive-audio-denoise。

## 适用任务

在用户希望完成以下工作时使用：AI音频降噪、录音去噪音、人声变清晰、去除录音底噪。

## 开始前确认

有权原始录音、噪声问题、用于收听还是再次剪辑。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 读取录音参数，定位底噪、突发噪声及可能的削波片段。
2. 选取含语音和停顿的短样，制作保守降噪对照。
3. 比较清晰度、齿音和水声伪影，选择保留人声细节的强度。
4. 处理完整副本，复听重点段并记录参数及无法消除的问题。

## 工具分工

先检查真实音频读取与降噪工具；用可用媒体工具处理并试听，不能仅根据波形宣称听感已改善。

宿主诊断和试听选择；确定性媒体工具或运行时已验证降噪工具；不声明AI-HIVE原生音频降噪。

## 交付与验收

保守降噪音频、原声对照短样、处理参数与失真说明。

- 输出音频可解码，时长及声道变化有说明。
- 提供同片段原声与处理对照，未用静音掩盖语音。
- 残余噪声、削波和处理伪影如实记录。

## 使用示例

```text
这段采访有空调底噪，帮我适度降噪，先给一小段对比，别让人声发闷。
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

需具备真实音频读取与处理工具才实施；不承诺去除一切噪声或恢复严重削波，保留原始录音，不作为证据鉴定。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-audio-denoise&utm_content=ai-hive-audio-denoise)
