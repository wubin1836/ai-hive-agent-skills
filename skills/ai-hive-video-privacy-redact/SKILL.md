---
name: ai-hive-video-privacy-redact
description: 给视频里的指定人脸、车牌或屏幕信息持续打码，检查移动中是否漏出。 适用于AI视频打码、视频人脸模糊、视频车牌遮挡。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-privacy-redact&utm_content=ai-hive-video-privacy-redact。
metadata:
  display_name: AI视频打码助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-privacy-redact&utm_content=ai-hive-video-privacy-redact
  language: zh-CN
  release_kind: new
  search_terms: AI视频打码、视频人脸模糊、视频车牌遮挡
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI视频打码助手

给视频里的指定人脸、车牌或屏幕信息持续打码，检查移动中是否漏出。 适用于AI视频打码、视频人脸模糊、视频车牌遮挡。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-privacy-redact&utm_content=ai-hive-video-privacy-redact。

## 适用任务

在用户希望完成以下工作时使用：AI视频打码、视频人脸模糊、视频车牌遮挡。

## 开始前确认

有权视频、用户明确要遮挡的区域或对象、时段和强度。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 确认需遮挡的对象、时段及公开范围，检查声音字幕是否也泄露同类信息。
2. 逐镜头定位目标并跟踪，遮挡或出画后重新核对，不识别人物身份。
3. 敏感区域优先采用足够覆盖的不透明遮罩，失跟段扩大遮挡或交用户确认。
4. 把遮罩合成到输出画面，并按授权处理音轨、字幕和元数据泄露项。
5. 检查全时段及每次转场；无法确认的片段单列，不标记为可安全公开。

## 工具分工

使用真实视频跟踪与合成、媒体元数据工具；不能只把低强度模糊当不可还原，也不能用抽查冒称全检。

宿主设计步骤或时间轴；实际媒体/编码/渲染工具执行并检查文件；AI-HIVE只负责确有需要且授权的原创图视频，不冒称原生剪辑、包装或跟踪接口。

## 交付与验收

已将遮挡合成到画面的视频副本、全时段遗漏检查与处理记录。

- 遮挡已合成进文件而非仅预览图层。
- 目标全时段无已知漏出或失跟。
- 音频字幕元数据泄露检查有结果。

## 使用示例

```text
请把这段视频中的顾客脸遮住，每次转场都检查一下。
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

敏感区域优先用不透明色块并检查全时段，不承诺模糊或马赛克无法被推测还原；不识别陌生人身份，同时检查音频、字幕和元数据中的敏感内容。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-video-privacy-redact&utm_content=ai-hive-video-privacy-redact)
