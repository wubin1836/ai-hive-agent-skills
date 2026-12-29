---
name: ai-hive-video-object-callout
description: 让说明标签跟着指定物体移动，检查转向或遮挡后有没有跟错。 适用于视频物体跟踪标注、箭头跟着物体移动、AI跟踪标签。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-object-callout&utm_content=ai-hive-video-object-callout。
metadata:
  display_name: AI视频跟踪标注助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-object-callout&utm_content=ai-hive-video-object-callout
  language: zh-CN
  release_kind: new
  search_terms: 视频物体跟踪标注、箭头跟着物体移动、AI跟踪标签
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI视频跟踪标注助手

让说明标签跟着指定物体移动，检查转向或遮挡后有没有跟错。 适用于视频物体跟踪标注、箭头跟着物体移动、AI跟踪标签。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-object-callout&utm_content=ai-hive-video-object-callout。

## 适用任务

在用户希望完成以下工作时使用：视频物体跟踪标注、箭头跟着物体移动、AI跟踪标签。

## 开始前确认

授权视频、用户指定物体、标签文字、起止时段。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 让用户指定目标及标注时段，在首个清晰帧确认目标区域和锚点。
2. 逐镜头跟踪锚点，保存轨迹并标记遮挡、出画或置信不足段。
3. 在失跟点人工补关键帧或暂隐标签，不让箭头移向别的对象。
4. 根据轨迹合成文字和箭头，检查遮挡关系与可读性。
5. 逐段回看尤其转场和遮挡位置，交付标注视频、轨迹和未解决段。

## 工具分工

使用真实跟踪、关键帧与视频合成工具；缺跟踪工具可人工逐段关键帧，不能虚报自动跟踪成功。

宿主设计步骤或时间轴；实际媒体/编码/渲染工具执行并检查文件；AI-HIVE只负责确有需要且授权的原创图视频，不冒称原生剪辑、包装或跟踪接口。

## 交付与验收

跟随目标的标签或箭头视频、运动轨迹与失跟片段清单。

- 可见时箭头落在指定目标上。
- 转场或失跟时标签不误指。
- 标注起止和输出视频时长正确。

## 使用示例

```text
这段视频里给旋钮加箭头，手移动时箭头仍要指着旋钮。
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

需真实跟踪和合成工具；不识别陌生人身份，遮挡严重时人工补关键帧。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-object-callout&utm_content=ai-hive-video-object-callout)
