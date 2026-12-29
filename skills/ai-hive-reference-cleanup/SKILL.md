---
name: ai-hive-reference-cleanup
description: 提供正文引用、已有参考文献表、用户提供的标准或期刊样例、可验证出版信息，帮助你得到去重后的文献表、正文与条目双向对应、格式化版本、缺失字段与待核验清单。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于参考文献格式整理、AI整理引用、参考文献去重。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-reference-cleanup&utm_content=ai-hive-reference-cleanup。
metadata:
  display_name: AI参考文献整理助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-reference-cleanup&utm_content=ai-hive-reference-cleanup
  language: zh-CN
  release_kind: new
  search_terms: 参考文献格式整理、AI整理引用、参考文献去重、正文引用对不上
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI参考文献整理助手

提供正文引用、已有参考文献表、用户提供的标准或期刊样例、可验证出版信息，帮助你得到去重后的文献表、正文与条目双向对应、格式化版本、缺失字段与待核验清单。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于参考文献格式整理、AI整理引用、参考文献去重。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-reference-cleanup&utm_content=ai-hive-reference-cleanup。

## 适用任务

在用户希望完成以下工作时使用：参考文献格式整理、AI整理引用、参考文献去重、正文引用对不上。

## 开始前确认

正文引用、已有参考文献表、用户提供的标准或期刊样例、可验证出版信息。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 解析正文引文和书目字段，确认用户指定的引用标准版本。
2. 依据作者、题名和已核验标识去重，保留可能同名的不同文献。
3. 双向检查正文与书目对应，按目标格式整理并标出缺字段。
4. 必要时真实查询出版信息，交付规范表、变更和待核验清单。

## 工具分工

宿主书目解析配合可用文件工具，元数据只从实际查到的出版方或可靠书目记录补充。

宿主文本、书目解析和文件工具；DOI或出版元数据只在真实检索后补齐。

## 交付与验收

去重后的文献表、正文与条目双向对应、格式化版本、缺失字段与待核验清单。

- 正文引文与书目对应或被列入异常清单。
- DOI、卷期页码有来源，不靠猜测补齐。
- 格式一致，去重未误删不同版本或不同作品。

## 使用示例

```text
按学校给的格式整理这份参考文献，找出正文引用了但列表里没有的条目。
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

不得猜DOI、页码、卷期或不存在的文献；标准版本以用户指定或实际核验为准。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-reference-cleanup&utm_content=ai-hive-reference-cleanup)
