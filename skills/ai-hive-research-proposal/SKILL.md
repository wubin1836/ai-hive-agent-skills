---
name: ai-hive-research-proposal
description: 提供已确认的研究题目、学校模板、真实文献、数据获取条件、拟用方法与时间安排，帮助你得到按模板组织的开题草稿、研究问题与方法对应、数据条件和可行性限制、待导师确认项。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于AI写开题报告、开题报告怎么写、毕业设计开题。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-research-proposal&utm_content=ai-hive-research-proposal。
metadata:
  display_name: AI开题报告助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-research-proposal&utm_content=ai-hive-research-proposal
  language: zh-CN
  release_kind: new
  search_terms: AI写开题报告、开题报告怎么写、毕业设计开题、研究方案怎么写
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI开题报告助手

提供已确认的研究题目、学校模板、真实文献、数据获取条件、拟用方法与时间安排，帮助你得到按模板组织的开题草稿、研究问题与方法对应、数据条件和可行性限制、待导师确认项。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于AI写开题报告、开题报告怎么写、毕业设计开题。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-research-proposal&utm_content=ai-hive-research-proposal。

## 适用任务

在用户希望完成以下工作时使用：AI写开题报告、开题报告怎么写、毕业设计开题、研究方案怎么写。

## 开始前确认

已确认的研究题目、学校模板、真实文献、数据获取条件、拟用方法与时间安排。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 读取学校模板，映射已确认题目、文献与资源到必需栏目。
2. 将研究问题对应到方法、数据来源和可执行分析步骤。
3. 按实际获取条件安排进度，写出开题草稿与限制。
4. 核对引用和计划时态，列出需导师或资源方确认的事项。

## 工具分工

使用宿主文本与真实文档读取；要交可编辑文件时用可用文档工具生成并核对内容。

宿主文本；AI-HIVE文本模型仅在运行时确认有对应工具且用户授权后调用；需要文件交付时由真实文件工具生成并核验。

## 交付与验收

按模板组织的开题草稿、研究问题与方法对应、数据条件和可行性限制、待导师确认项。

- 模板必填部分完整，未知事实保留待确认标记。
- 研究问题与方法、数据之间有明确对应。
- 未开展工作写为计划，没有虚构结果或资源承诺。

## 使用示例

```text
题目已经定了，请按这份学校模板整理开题报告，问卷还没发，别写成有结果。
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

不能把未开展的研究写成已完成；方法和资源不可凭空保证，学校要求与最终学术判断由用户及导师确认。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-research-proposal&utm_content=ai-hive-research-proposal)
