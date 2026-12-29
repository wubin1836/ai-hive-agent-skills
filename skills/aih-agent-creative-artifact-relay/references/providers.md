# 产品适用边界与来源

研究核查日期：2026-10-12。以下为官方公开资料研究的存档，不是运行测试、已安装连接器或收费承诺。产品仅作为本工作流的适用对象，不把不同品牌拆成近似技能。执行前按用户选定的平台重新发现真实能力；Flowith及Relevance若列为待核，不生成调用命令。

## WaveSpeedAI

- 证据级别：官方文档；账号实测：否。
- 公开能力：图像、视频、音频、3D 生成的 Agent Skills、CLI 与 MCP。
- 执行位置：云端生成服务。
- 连接形式：API / CLI / MCP / 插件。
- 限制：本机 Agent 可调云生成；必须校验模型当前参数、成本和产物文件。
- 来源：[官方资料1](https://github.com/WaveSpeedAI/agent-skills)。

## fal

- 证据级别：官方产品页；账号实测：否。
- 公开能力：经 MCP 将多媒体模型发现与生成接入外部 Agent。
- 执行位置：云端模型执行。
- 连接形式：API / MCP。
- 限制：是创作能力供应，不据此称完整云端个人 Agent；生成任务需成本与素材许可控制。
- 来源：[官方资料1](https://blog.fal.ai/connect-your-ai-to-1-000-models-with-the-fal-mcp-server/)。

## Replicate

- 证据级别：官方文档；账号实测：否。
- 公开能力：搜索、比较和运行模型，读取 prediction 状态。
- 执行位置：云端模型执行；MCP 可本地或托管。
- 连接形式：API / MCP / Skills。
- 限制：本地 MCP 进程不等于模型本地执行；异步任务应回核而非重复提交。
- 来源：[官方资料1](https://replicate.com/docs/reference/mcp/)。

## 302.AI / 302 AI Studio

- 证据级别：官方文档；账号实测：否。
- 公开能力：模型/API 聚合、Agent 配置、MCP、桌面客户端、云沙箱与文件交互。
- 执行位置：桌面入口配合远端隔离沙箱。
- 连接形式：桌面 + 云沙箱 + API Agent。
- 限制：有明确产品线扩展证据；云沙箱不是用户本机，文件需要明确传递。
- 来源：[官方资料1](https://studio.302.ai/zh)、[官方资料2](https://help.302.ai/docs/agent)、[官方资料3](https://302.ai/blog/302-ai-launchpad-302-ai-client-beginner-friendly-tool-for-vibe-coding/)。

## SpringBrand

- 证据级别：官方产品页；账号实测：否。
- 公开能力：GTM 工具与插件市场，广告、SEO、社媒、电商、CRM；统一余额。
- 执行位置：云端能力供应；提供自有 Agent 入口。
- 连接形式：API / MCP / 自有 Agent。
- 限制：首页功能与数量属厂商声明；没有实测各连接器，更不能据此断定中转站转型。
- 来源：[官方资料1](https://springbrand.ai/)。

## Hermes Agent / Desktop / Cloud

- 证据级别：官方文档；账号实测：否。
- 公开能力：桌面默认本地后端，可接自建远端后端或 Hermes Cloud。
- 执行位置：本地后端或云端后端；按会话选择。
- 连接形式：桌面 + 远端 Gateway + 托管云。
- 限制：连接远端后端不自动授予本机文件；模型、计算、存储和工具成本分别考虑。
- 来源：[官方资料1](https://hermes-agent.nousresearch.com/docs/user-guide/desktop)、[官方资料2](https://portal.nousresearch.com/cloud)。

## 腾讯 WorkBuddy / 小程序

- 证据级别：官方文档；账号实测：否。
- 公开能力：小程序切换云上模式或连接电脑，查看、追问和中断任务。
- 执行位置：云沙箱或本机桌面 WorkBuddy。
- 连接形式：手机入口 + 双执行环境。
- 限制：本机模式需桌面端运行且同一微信账号；环境切换不保证任意任务无缝迁移。
- 来源：[官方资料1](https://www.codebuddy.cn/docs/workbuddymini/quick-start/Quickstart)。

## Manus / Cue / My Computer / Browser Operator

- 证据级别：官方文档；账号实测：否。
- 公开能力：云电脑、桌面本机 CLI 文件工作和本地浏览器连接。
- 执行位置：云电脑、本机终端与本地浏览器是不同环境。
- 连接形式：云任务 + 本机/浏览器授权入口。
- 限制：本轮重点更新 Manus 执行环境；Cue 名称沿用既有映射，未独立实测消息接力。
- 来源：[官方资料1](https://help.manus.im/en/articles/15392128-how-to-set-up-and-access-your-cloud-computer)、[官方资料2](https://help.manus.im/en/articles/14320382-troubleshooting-the-my-computer-feature-not-appearing-or-connecting)、[官方资料3](https://manus.im/en/blog/manus-browser-operator)。
