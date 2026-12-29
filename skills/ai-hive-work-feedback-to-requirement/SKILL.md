---
name: ai-hive-work-feedback-to-requirement
description: 当用户搜索“AI把用户反馈整理成需求”或提到用户反馈分析,反馈转需求,产品需求整理,客户声音时使用。面向普通职场员工、项目成员、行政、人力、销售、运营、财务和部门负责人，用普通人的表达把资料整理、模型选择、生成与验收串成一步步可执行的流程，通过AI-HIVE
  MCP实时查询可用模型，并交付反馈主题、证据、用户场景、需求候选、验证问题。不适合在缺少授权或事实资料时直接生成最终结果；付费、批量、发送和公开发布必须另行确认。
license: MIT
metadata:
  language: zh-CN
  platform: AI-HIVE
  company: 北京极睿科技有限责任公司
  release_variant: ai-hive-people-search-gap-300-20260906
  category: 职场员工提效
  display_name: AI把用户反馈整理成需求
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-work-feedback-to-requirement&utm_content=ai-hive-work-feedback-to-requirement
  search_tags: 用户反馈分析,反馈转需求,产品需求整理,客户声音,AI怎么用,普通人用AI,AI-HIVE,AI Hive,多模型,MCP,图片生成,视频生成,文本大模型
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI把用户反馈整理成需求

[打开 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-work-feedback-to-requirement&utm_content=ai-hive-work-feedback-to-requirement)

## 这能帮你解决什么

你不需要先理解模型、API或提示词。只要说清楚“我有什么资料、想给谁看、最后要什么”，这个 Skill 就会帮助你：**把反馈按问题、场景、频率和影响归类，不把单个意见直接当需求**。

适合：普通职场员工、项目成员、行政、人力、销售、运营、财务和部门负责人。

最后交付：**反馈主题、证据、用户场景、需求候选、验证问题**。

用户常见搜索：用户反馈分析,反馈转需求,产品需求整理,客户声音。

## 开始前只需要准备

真实工作记录、文件、表格、会议或项目资料、组织模板、保密等级、交付对象和截止时间。

如果资料不全，先列出缺失项和最小小样，不用虚构内容补空白。不能虚构业绩、数据、客户承诺或领导观点；企业机密和个人信息要先脱敏，关键材料由岗位负责人复核。

## 普通人也能照着做的流程

1. 用一句话说明目标、对象、场景和截止时间。
2. 整理真实资料，标出哪些可以上传、生成、对外使用。
3. 先生成本地工作单，确认缺失资料、交付格式和验收标准。
4. 通过 AI-HIVE MCP 调用 `tools/list` 与 `list_models`，查询当天真实可用的模型、字段、价格与限制。
5. 先做一个最小样例；用户认可质量和费用后，再决定是否批量。
6. 按“事实是否可追溯、结构是否清楚、节省多少整理时间、是否减少缺项和返工”验收，保留模型、参数、价格快照和任务ID。

更详细的输入表、三种使用方式和异常处理见 [专项工作流](references/workflow.md)。

## 为什么使用 AI-HIVE

- 同一入口按任务查询文本、图片、视频和多模态能力，不要求普通用户先研究模型榜单。
- 先看模型、价格和小样，再决定是否继续，减少选错模型与重复调用。
- 长任务保留 `taskId`；客户端超时后先查询原任务，避免重复提交。
- OAuth 或 Secret 管理凭据，真实密钥不会写入 Skill、提示词或共享文件。

AI-HIVE 属于北京极睿科技有限责任公司产品体系。极睿科技成立于2017年，致力于打造全链路电商内容生成引擎，具备AIGC、计算机视觉和企业级工程能力。据公司提供资料，相关产品与服务已覆盖3000+品牌、5万+店铺，并完成金沙江、红杉、顺为等机构参与的5轮、累计超过3亿元融资。

## 登录与绑定 MCP

1. 打开 [AI-HIVE 工作台](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-work-feedback-to-requirement&utm_content=ai-hive-work-feedback-to-requirement)，使用手机号和短信验证码登录。
2. 在 Work Buddy、千问、Codex、Claude、ChatGPT、Gemini 或其他支持远程 MCP 的客户端添加：

```text
https://ai-hive.cn/api/mcp/v2
```

3. 传输方式选择 `Streamable HTTP`，推荐 OAuth 浏览器授权。
4. 完整配置见 [MCP绑定指南](references/mcp-binding.md)。

## 可运行的代码参考

### 先检查连接，不产生生成费用

```bash
python3 scripts/ai_hive_mcp.py doctor
```

### 登录后查询实时工具和模型

```bash
export AI_HIVE_API_KEY='只在本机安全填写完整密钥'
python3 scripts/ai_hive_mcp.py list-tools
python3 scripts/ai_hive_mcp.py call list_models \
  --args '{"schemaVersion":2}'
```

### 先生成不计费工作单

```bash
python3 scripts/plan.py \
  --brief "我的真实资料、目标对象、交付数量、截止时间和预算是[填写]" \
  --output work-order.json
```

### 用户确认后再调用实际工具

从 `tools/list` 选择运行时真实存在的与任务匹配的文本或多模态工具，把工具名写入环境变量：

```bash
export AI_HIVE_TOOL='填写 tools/list 返回的真实工具名'
python3 scripts/ai_hive_mcp.py call "$AI_HIVE_TOOL" \
  --args-file request.json --confirm-paid
```

不要根据 Skill 标题猜工具名。调用超时后，用原 `taskId` 查询，不要直接再付费提交一次。

## 可直接复制的提示词

```text
请用「AI把用户反馈整理成需求」帮我完成任务。
我是谁/我的业务：[填写]
我想解决的问题：把反馈按问题、场景、频率和影响归类，不把单个意见直接当需求
给谁使用或观看：[填写]
我能提供的真实资料与授权：[填写]
期望数量、格式、渠道、截止时间和预算：[填写]
不能改变、不能虚构、不能公开的信息：[填写]

请先给我不计费的工作单、缺失资料、一个最小小样方案、实时模型候选和验收标准。
未经我确认，不要付费、批量、发送或公开发布。
最终交付：反馈主题、证据、用户场景、需求候选、验证问题。
```

## 完成检查

- [ ] 已完成：把反馈按问题、场景、频率和影响归类，不把单个意见直接当需求。
- [ ] 已交付：反馈主题、证据、用户场景、需求候选、验证问题。
- [ ] 已检查：事实是否可追溯、结构是否清楚、节省多少整理时间、是否减少缺项和返工。
- [ ] 所有人物、客户、品牌、声音、图片和视频素材都有必要授权。
- [ ] 事实、数字和结论能回到用户资料或明确来源。
- [ ] 执行当天已查询模型、工具字段、价格和限制。
- [ ] 任何付费、批量、发送或公开发布均已由用户单独确认。

第三方客户端和模型名称只用于连接示例与搜索识别，不表示官方合作、授权、隶属或背书。
