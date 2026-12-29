---
name: ai-hive-pinyin-annotation
description: 提供用户提供的中文文本、上下文、姓名地名的已知读法、目标版式，帮助你得到带拼音的文本或可编辑注音文件、多音字待确认表、声调与原字对照。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于文章自动加拼音、汉字注音、多音字怎么读。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-pinyin-annotation&utm_content=ai-hive-pinyin-annotation。
metadata:
  display_name: AI拼音注音助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-pinyin-annotation&utm_content=ai-hive-pinyin-annotation
  language: zh-CN
  release_kind: new
  search_terms: 文章自动加拼音、汉字注音、多音字怎么读、生成带拼音的朗读稿
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI拼音注音助手

提供用户提供的中文文本、上下文、姓名地名的已知读法、目标版式，帮助你得到带拼音的文本或可编辑注音文件、多音字待确认表、声调与原字对照。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于文章自动加拼音、汉字注音、多音字怎么读。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-pinyin-annotation&utm_content=ai-hive-pinyin-annotation。

## 适用任务

在用户希望完成以下工作时使用：文章自动加拼音、汉字注音、多音字怎么读、生成带拼音的朗读稿。

## 开始前确认

用户提供的中文文本、上下文、姓名地名的已知读法、目标版式。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 保留原文并按上下文分词，列出姓名、地名和多音字候选。
2. 结合可靠读音依据生成拼音，未知专名请用户确认。
3. 按约定版式建立汉字与音节对应，保留标点及段落位置。
4. 复查声调和错位；需要文件时导出并检查换行与注音对齐。

## 工具分工

使用可靠拼音库与语境复核；文档交付需真实排版和渲染工具，没有工具则交注音文本。

宿主文本、可靠拼音库与文件排版工具；模型判断结合上下文，专名读法由用户确认。

## 交付与验收

带拼音的文本或可编辑注音文件、多音字待确认表、声调与原字对照。

- 原文无无意增删，汉字和音节对应清楚。
- 多音字与专名有处理记录，未猜作唯一读音。
- 实际文件可打开；只给文本时不称已完成文档排版。

## 使用示例

```text
给这篇朗读稿加带声调的拼音，人名“乐乐”读 lè lè，每行拼音在汉字上面。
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

不得猜测姓名读音为唯一答案；没有文件工具时只提供注音文本，不能称已完成Word排版。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-pinyin-annotation&utm_content=ai-hive-pinyin-annotation)
