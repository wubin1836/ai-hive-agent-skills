---
name: ai-hive-math-formula-ocr
description: 把截图里的数学公式转成可编辑表达，并渲染回看，检查分数、根号和上下标有没有识别错。 适用于图片公式转LaTeX、公式截图转可编辑、手写公式识别。
  使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-math-formula-ocr&utm_content=ai-hive-math-formula-ocr。
metadata:
  display_name: AI公式识别助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-math-formula-ocr&utm_content=ai-hive-math-formula-ocr
  language: zh-CN
  release_kind: new
  search_terms: 图片公式转LaTeX、公式截图转可编辑、手写公式识别、公式转Word公式
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI公式识别助手

把截图里的数学公式转成可编辑表达，并渲染回看，检查分数、根号和上下标有没有识别错。 适用于图片公式转LaTeX、公式截图转可编辑、手写公式识别。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-math-formula-ocr&utm_content=ai-hive-math-formula-ocr。

## 适用任务

在用户希望完成以下工作时使用：图片公式转LaTeX、公式截图转可编辑、手写公式识别、公式转Word公式。

## 开始前确认

清晰的有权公式图片、目标格式、上下标与变量的已知含义。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 按公式区域读取清晰图像，确认目标格式和已知变量。
2. 先还原分数、根号、括号、矩阵及上下标层级，再转写符号。
3. 为1与l、0与O等歧义标位置并请求核实，不静默猜定。
4. 用实际公式工具生成源码并渲染，对照原图逐层检查结构。
5. 按用户目标交源码或可编辑公式文件，附渲染图与未决歧义。

## 工具分工

真实视觉或数学OCR加LaTeX渲染；写Word公式需实际OMML转换工具，不能将位图粘贴称为可编辑公式。

真实视觉或数学OCR读取，LaTeX/公式文件工具渲染；Word公式转换需实际可用的OMML工具。

## 交付与验收

LaTeX或实际工具支持的可编辑公式、渲染回看、符号与上下标歧义清单。

- 分数根号括号作用范围正确。
- 上下标、矩阵行列与原图一致。
- 源码可解析，未验证格式明确标注。

## 使用示例

```text
把这张公式截图转成LaTeX，渲染出来和原图对照，像1还是l看不清的地方标出来。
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

看不清的符号不猜；无编译或公式写入工具时只交明确标注的源码，不把截图当可编辑公式，不强制付费媒体生成。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-math-formula-ocr&utm_content=ai-hive-math-formula-ocr)
