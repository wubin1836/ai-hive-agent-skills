---
name: ai-hive-spreadsheet-to-app
description: 提供脱敏样表、字段规则、查改流程、权限和保存要求，帮助你得到可新增查询修改记录的本地应用原型、导入导出、字段验证和测试。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于Excel变成小软件、表格转应用、做一个管理工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-spreadsheet-to-app&utm_content=ai-hive-spreadsheet-to-app。
metadata:
  display_name: AI表格转管理工具助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-spreadsheet-to-app&utm_content=ai-hive-spreadsheet-to-app
  language: zh-CN
  release_kind: new
  search_terms: Excel变成小软件、表格转应用、做一个管理工具、表格数据录入系统
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI表格转管理工具助手

提供脱敏样表、字段规则、查改流程、权限和保存要求，帮助你得到可新增查询修改记录的本地应用原型、导入导出、字段验证和测试。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于Excel变成小软件、表格转应用、做一个管理工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-spreadsheet-to-app&utm_content=ai-hive-spreadsheet-to-app。

## 适用任务

在用户希望完成以下工作时使用：Excel变成小软件、表格转应用、做一个管理工具、表格数据录入系统。

## 开始前确认

脱敏样表、字段规则、查改流程、权限和保存要求 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 读取脱敏样表，定义记录主键、字段类型和必填校验规则。
2. 实现本地录入、查询、修改及约定的删除流程，隔离原始表格。
3. 接入本地保存和导入导出，处理空值、重复主键与格式错误。
4. 执行增改查、重启读取和导出回读测试，交付原型及限制说明。

## 工具分工

宿主编码结合可用表格解析、本地数据库或文件存储工具；不把本地原型承诺为多用户生产系统。

宿主编码、本地数据存储与测试工具；纯管理原型无须强制付费生成

## 交付与验收

可新增查询修改记录的本地应用原型、导入导出、字段验证和测试

- 有效记录保存后可重新打开，原表未被覆盖。
- 非法输入被提示，重复主键按确定规则处理。
- 导出回读后关键字段与记录数一致。

## 使用示例

```text
把这张设备借用表做成本地小工具，能登记、搜索和归还，再导出 Excel。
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

默认脱敏样本与本地演示，不覆盖原Excel；多用户权限、备份、生产数据和外部系统对接需另行验收

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-spreadsheet-to-app&utm_content=ai-hive-spreadsheet-to-app)
