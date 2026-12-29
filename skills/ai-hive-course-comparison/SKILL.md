---
name: ai-hive-course-comparison
description: 提供候选课程官方大纲、价格与安排、个人基础、学习目标、时间及预算，帮助你得到课程范围与先修条件对比、重复内容和缺口、适配理由、试听应核实的问题。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于课程怎么选、两个课程哪个好、课程大纲对比。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-comparison&utm_content=ai-hive-course-comparison。
metadata:
  display_name: AI选课顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-comparison&utm_content=ai-hive-course-comparison
  language: zh-CN
  release_kind: new
  search_terms: 课程怎么选、两个课程哪个好、课程大纲对比、买课前怎么判断
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI选课顾问

提供候选课程官方大纲、价格与安排、个人基础、学习目标、时间及预算，帮助你得到课程范围与先修条件对比、重复内容和缺口、适配理由、试听应核实的问题。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于课程怎么选、两个课程哪个好、课程大纲对比。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-comparison&utm_content=ai-hive-course-comparison。

## 适用任务

在用户希望完成以下工作时使用：课程怎么选、两个课程哪个好、课程大纲对比、买课前怎么判断。

## 开始前确认

候选课程官方大纲、价格与安排、个人基础、学习目标、时间及预算。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 提取学习目标、现有基础、预算和可投入时间作为比较条件。
2. 读取候选课程官方大纲，核对先修要求、内容与作业安排。
3. 逐项比较覆盖、重复、缺口及当前费用和开课时间。
4. 给出有条件的适配结论，列出试听或咨询必须核实的问题。

## 工具分工

用真实网页或文件读取核对官方资料；无法联网时仅比较已给材料并标明时效未核验。

宿主文本与网页/文件读取；价格、开课时间及承诺需核验官方当前信息，不自动购买。

## 交付与验收

课程范围与先修条件对比、重复内容和缺口、适配理由、试听应核实的问题。

- 比较使用相同维度，无法确认项没有硬填。
- 当前价格和安排附实际来源及核验日期。
- 推荐理由对应用户目标，不将宣传承诺当学习效果证据。

## 使用示例

```text
这两个数据分析课程我只能选一个，我会 Excel、不会编程，每周有六小时。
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

不保证培训效果、就业、证书含金量或退费结果；缺少可靠课程资料时明确无法比较。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-comparison&utm_content=ai-hive-course-comparison)
