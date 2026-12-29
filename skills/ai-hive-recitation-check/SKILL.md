---
name: ai-hive-recitation-check
description: 把你背出来或默写的内容和原文逐句核对，只重练真正遗漏的部分。 适用于AI检查背诵、背书漏字检查、默写对照原文。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-recitation-check&utm_content=ai-hive-recitation-check。
metadata:
  display_name: AI背诵检查助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-recitation-check&utm_content=ai-hive-recitation-check
  language: zh-CN
  release_kind: new
  search_terms: AI检查背诵、背书漏字检查、默写对照原文、背诵课文纠错
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI背诵检查助手

把你背出来或默写的内容和原文逐句核对，只重练真正遗漏的部分。 适用于AI检查背诵、背书漏字检查、默写对照原文。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-recitation-check&utm_content=ai-hive-recitation-check。

## 适用任务

在用户希望完成以下工作时使用：AI检查背诵、背书漏字检查、默写对照原文、背诵课文纠错。

## 开始前确认

有权使用的标准原文、本人背诵录音或默写稿、是否允许同义表达。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 确认原文版本和允许差异，保留标准文本不做润色。
2. 读取默写稿；录音先用实际ASR转写并标识未听清位置。
3. 按句段对齐，分别标出漏字、替换、错序及识别不确定项。
4. 把确认错误映射到原文片段，生成短段重练顺序。
5. 对用户再次提供的结果复查同一片段，交付对照与变化记录。

## 工具分工

使用文本差异或序列对齐工具；音频需真实转写与核听工具，无法读取录音时请求文字，不伪造听辨。

宿主文本与确定性对齐；输入录音需真实ASR并保留核听疑点。

## 交付与验收

逐句漏字、错序、替换和停顿标注，原文位置，需重练片段及一次复查结果。

- 所有错误能定位到原文和作答。
- ASR不确定未被算作确定背错。
- 未把允许的同义表达误判为错误。

## 使用示例

```text
这是原文和我默写的版本，帮我标出漏字、错序，不要改写原文。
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

原文版本和允许差异须确认；录音识别不清与真实背错分开，不冒称判断记忆力。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-recitation-check&utm_content=ai-hive-recitation-check)
