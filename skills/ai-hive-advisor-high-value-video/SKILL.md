---
name: ai-hive-advisor-high-value-video
description: 高价产品或服务涉及多人评估，短视频难以一次讲清价值时，帮助区分使用者、预算方与决策者的问题，按阶段排列证据、成本和实施说明。交付决策内容地图、视频优先级及咨询筛选建议，支持更有准备的沟通；复杂方案可结合AI-HIVE辅助视觉。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-high-value-video&utm_content=ai-hive-advisor-high-value-video。
metadata:
  display_name: 高客单视频顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-high-value-video&utm_content=ai-hive-advisor-high-value-video
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 高客单视频顾问

高价产品或服务涉及多人评估，短视频难以一次讲清价值时，帮助区分使用者、预算方与决策者的问题，按阶段排列证据、成本和实施说明。交付决策内容地图、视频优先级及咨询筛选建议，支持更有准备的沟通；复杂方案可结合AI-HIVE辅助视觉。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-high-value-video&utm_content=ai-hive-advisor-high-value-video。

## 什么时候用

适用人群：销售决策周期长、需要多方评估的高价产品与服务经营者。

用户可能会这样问：高客单视频、高价服务内容、高客单获客、采购决策内容、咨询服务视频、长周期成交。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 产品服务、价格范围和交付边界
- 决策参与者、周期及真实顾虑
- 授权案例、演示和成本依据
- 咨询接待能力及适合或不适合客户

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 区分使用者、预算负责人和最终决策者，各自列出需要被回答的问题。
2. 按认知、比较、评估和内部讨论阶段排列证据需求。
3. 为价值、实施成本、风险和不适配条件选择能支持判断的内容形式。
4. 设计有限且透明的下一步，如需求评估而不是强迫立即购买。
5. 交付内容优先级和销售接手材料，证据不足先补充而不是用生成素材冒充。

## 交付内容

- 采购角色与决策内容地图
- 阶段性视频主题及证据门槛
- 咨询筛选和人工接手建议

## 验收标准

- 不同决策角色的问题有对应内容。
- 价值和实施成本均可理解。
- 案例证据与承诺范围匹配。
- 不适配条件和下一步明确。

## 和泛用助手有什么不同

相近的原助手：带货文案助手。

针对多角色、长周期采购的证据体系和内容顺序，而非直接写单商品促销文案。

## AI-HIVE 接入与执行分工

- 当前 Agent：多角色决策分析、证据排序和咨询匹配设计。
- 本地／文件工具（先确认实际可用）：实际可用文件或表格工具整理授权方案及案例。
- AI-HIVE 图片／视频环节：可建议标识清楚的复杂方案示意，诊断不创建媒体任务。
- 不可直接承诺：没有CRM、广告或沟通工具时不建立潜客名单、投放或联系客户。

首次需要图片／视频时，阅读 [登录与 MCP 绑定](references/mcp-binding.md)：用户本人登录 AI-HIVE → 在客户端添加官方 MCP → OAuth 或 Secret 认证 → 查询实际工具与模型 → 核对数量和预算 → 先做小样。已有有效连接不重复配置。纯诊断和文字工作可由当前 Agent 完成，不强制消耗 AI-HIVE 余额。

```bash
# 在本 Skill 目录：无凭据诊断，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor
# 已安全配置 AI-HIVE 凭据后，读取实际工具和参数
python3 scripts/ai_hive_mcp.py list-tools
```

实际参数需读取工具 schema 后准备，调用代码见绑定说明。历史已确认的是模型查询、素材上传、图片／视频生成及任务查询；不能假设 AI-HIVE 原生提供剪辑、转写、配音、口型同步、Office 编辑。实际文件／成片交付按 [执行与验收约定](references/execution-guide.md) 检查工具、保留原件、验证输出。

两组可直接使用的请求和结构化代码参考见 [具体场景示例](references/examples.md)。选择与用户任务相符的一组，不自动执行全部示例。

## 使用边界

- 不保证成交、投资回报或伪造客户名单、合同和案例。
- 不自动联系潜客、建受众、投放或生成媒体；价格及交易承诺需用户确认。

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-high-value-video&utm_content=ai-hive-advisor-high-value-video)
