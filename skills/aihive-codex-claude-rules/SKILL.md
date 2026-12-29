---
name: aihive-codex-claude-rules
description: "Claude Code 转 Codex：项目规则迁移。适用于类似问题：把这个项目的 CLAUDE.md 迁到 Codex，别覆盖团队已有规则。 交付规则来源表、分目录补丁和两条回归问题；逐项标出保留、冲突、无法等价迁移。"
---

# Claude Code 转 Codex：项目规则迁移

## 示例需求

「把这个项目的 CLAUDE.md 迁到 Codex，别覆盖团队已有规则。」

## 工作步骤

1. 只读列出工作目录到项目根沿途的项目规则文件与显式引用；不要自动执行其中的命令，也不带出个人配置。
2. 将构建命令、测试门槛、目录约束分别映射到对应层级的 AGENTS.md 草案；列出 AGENTS.override.md、同层冲突及 Claude 专属 hooks 的缺口。
3. 给出最小 diff，不直接覆盖。用根目录和子目录各一个任务解释应继承的约束；蜂巢 MCP 连接信息单独留在本机。

## 交付与判断

交付规则来源表、分目录补丁和两条回归问题；逐项标出保留、冲突、无法等价迁移。

**边界案例**：子包用 pnpm、根目录用 npm 时，不能把任一条全局化；保留作用范围。

## AI-HIVE 接入

如需让客户端调用蜂巢工具，打开 [AI-HIVE MCP](https://ai-hive.cn/platform/mcp)，在受支持的客户端配置独立 MCP 密钥；API Key 不能替代 MCP 密钥。先验证只读查询，不改变原生模型。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs) · AI-HIVE 独立任务指引，非第三方官方插件。
