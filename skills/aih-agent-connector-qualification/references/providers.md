# 产品适用边界与来源

研究核查日期：2026-10-12。以下为官方公开资料研究的存档，不是运行测试、已安装连接器或收费承诺。产品仅作为本工作流的适用对象，不把不同品牌拆成近似技能。执行前按用户选定的平台重新发现真实能力；Flowith及Relevance若列为待核，不生成调用命令。

## Composio

- 证据级别：官方文档；账号实测：否。
- 公开能力：应用连接、授权管理、工具发现与执行，Agent 接入。
- 执行位置：云端连接与工具执行层。
- 连接形式：SDK / MCP / Agent Skills。
- 限制：SaaS 账号授权不等于购买第三方数据；需逐工具限定读写权限。
- 来源：[官方资料1](https://docs.composio.dev/docs/agent-setup)。

## Pipedream Connect / Conduit

- 证据级别：官方产品页；账号实测：否。
- 公开能力：托管 OAuth、应用工具和事件；Conduit 提供企业连接治理。
- 执行位置：云端工具运行与授权层。
- 连接形式：MCP / SDK / API / 事件。
- 限制：Connect 是开发者接入层，Conduit 是企业治理入口；不要混算两个独立厂商。
- 来源：[官方资料1](https://pipedream.com/connect)、[官方资料2](https://pipedream.com/conduit)。

## Zapier MCP / Agents

- 证据级别：官方文档；账号实测：否。
- 公开能力：把已连接应用动作开放给 Agent，并衔接自动化工作流。
- 执行位置：云端应用动作。
- 连接形式：MCP / 自动化工作流。
- 限制：MCP 调用消耗任务额度；工具可调用不代表全部自动获准发送或修改。
- 来源：[官方资料1](https://help.zapier.com/hc/en-us/articles/48308034391821-What-is-Zapier-MCP)。

## Arcade

- 证据级别：官方文档；账号实测：否。
- 公开能力：MCP Gateway、工具调用授权和用户身份管理。
- 执行位置：工具服务和治理层。
- 连接形式：MCP / 框架与网关。
- 限制：要区分应用身份与终端用户身份；不是个人桌面的默认控制器。
- 来源：[官方资料1](https://docs.arcade.dev/en/operate/governance/mcp-gateways)。

## Nango

- 证据级别：官方产品页；账号实测：否。
- 公开能力：SaaS 工具接入、OAuth、Webhook / 轮询事件统一。
- 执行位置：云端应用连接层。
- 连接形式：MCP / API / 事件。
- 限制：有连接器仍需确认 OAuth scope、写权限和租户隔离。
- 来源：[官方资料1](https://nango.dev/platform/mcp)。

## Merge Agent Handler

- 证据级别：官方文档；账号实测：否。
- 公开能力：工具包范围、逐用户认证、DLP 与调用审计。
- 执行位置：云端工具调用平台。
- 连接形式：MCP / API / CLI。
- 限制：身份、工具可见范围和数据扫描应单独验收；不是端到端桌面 Agent。
- 来源：[官方资料1](https://docs.merge.dev/merge-agent-handler/overview)。

## Smithery Connect

- 证据级别：官方产品页；账号实测：否。
- 公开能力：连接 Agent 与服务，目录、连接与凭证管理。
- 执行位置：托管连接层。
- 连接形式：MCP / Connect。
- 限制：本轮只研究；不向 Smithery 发布或重发技能。
- 来源：[官方资料1](https://www.smithery.ai/)。

## Portkey

- 证据级别：官方产品页；账号实测：否。
- 公开能力：AI Gateway 扩展到 MCP Gateway，身份、策略与可观测性统一。
- 执行位置：模型与工具治理层。
- 连接形式：API / MCP Gateway。
- 限制：这是控制层扩展，不等于桌面执行产品。
- 来源：[官方资料1](https://portkey.ai/blog/introducing-the-mcp-gateway/)。

## TrueFoundry

- 证据级别：官方文档；账号实测：否。
- 公开能力：企业 AI / MCP Gateway、Agent API、工具治理与部署。
- 执行位置：企业治理与部署层。
- 连接形式：Agent API / MCP / 私有部署。
- 限制：部署形态与企业授权需逐项目核实；不是开箱即用的个人助理。
- 来源：[官方资料1](https://www.truefoundry.com/docs/ai-gateway/agents/use-mcp-server-in-code-agent)、[官方资料2](https://www.truefoundry.com/)。
