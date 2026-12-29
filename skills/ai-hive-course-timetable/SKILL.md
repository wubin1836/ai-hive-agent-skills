---
name: ai-hive-course-timetable
description: 把学校课表转换成具体日期的课程安排，避免单双周或调课记错。 适用于AI制作课程表、课程表导入日历、单双周课表。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-timetable&utm_content=ai-hive-course-timetable。
metadata:
  display_name: AI课程表助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-timetable&utm_content=ai-hive-course-timetable
  language: zh-CN
  release_kind: new
  search_terms: AI制作课程表、课程表导入日历、单双周课表、截图课表变日程
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI课程表助手

把学校课表转换成具体日期的课程安排，避免单双周或调课记错。 适用于AI制作课程表、课程表导入日历、单双周课表。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-timetable&utm_content=ai-hive-course-timetable。

## 适用任务

在用户希望完成以下工作时使用：AI制作课程表、课程表导入日历、单双周课表、截图课表变日程。

## 开始前确认

正式课表、学期起止、节次时间、单双周及停课调课记录。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 提取课程、节次、星期、周次和教室，核对学期第一周的实际日期。
2. 建立节次到时钟时间的映射，分别展开单周、双周和指定周。
3. 叠加学校确认的停课调课，保留变更来源而非猜节假日安排。
4. 检查同日重叠、学期外日期和异常跨度，抽查首周与奇偶周。
5. 生成可打印课表及带稳定事件标识的ICS，解析回读核对事件数。

## 工具分工

使用确定性日期时区和ICS库，截图读取需实际OCR；默认导出文件，日历导入另行授权。

宿主解析，确定性日期计算与ICS工具，实际OCR可选；日历导入需另行授权。

## 交付与验收

按真实日期展开的课程日历、单双周和节假日冲突清单、可打印课表及可验证的ICS。

- 首周与单双周日期计算正确。
- 调课和停课无重复课程残留。
- ICS可解析且事件数与展开表一致。

## 使用示例

```text
这是我的单双周课表，第一周从9月7日开始，请生成可导入日历的文件。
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

以学校确认版本为准；日历写入、提醒和共享需对应工具及授权，默认只输出文件。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-course-timetable&utm_content=ai-hive-course-timetable)
