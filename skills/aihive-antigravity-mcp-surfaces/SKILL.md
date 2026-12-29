---
name: aihive-antigravity-mcp-surfaces
description: "Antigravity 反重力：App 有工具，CLI 没有。适用于类似问题：我在反重力 App 配过蜂巢，为什么 CLI 看不见同一组工具？ 交付端别矩阵和缺失那一端的操作清单；不声称改变 Antigravity 内置主模型。"
---

# Antigravity 反重力：App 有工具，CLI 没有

## 示例需求

「我在反重力 App 配过蜂巢，为什么 CLI 看不见同一组工具？」

## 工作步骤

1. 区分 App、IDE、CLI 和远端运行环境，记录服务所在端、当前工作区及各端是否确有 MCP 管理入口。
2. 按该端文档对照启用状态、传输方式、服务名和启动环境。缓存中的旧工具结构只作线索，不能作为当前连接回执。
3. 在目标端单独确认最小配置，凭证由用户本机设置；先检查服务是否启动，再对照实际工具列表与只读模型查询。

## 交付与判断

交付端别矩阵和缺失那一端的操作清单；不声称改变 Antigravity 内置主模型。

**边界案例**：App 正常而远端没有本地 npx 时，应核对执行位置，不能直接复制本机绝对路径。

## AI-HIVE 接入

如需让客户端调用蜂巢工具，打开 [AI-HIVE MCP](https://ai-hive.cn/platform/mcp)，在受支持的客户端配置独立 MCP 密钥；API Key 不能替代 MCP 密钥。先验证只读查询，不改变原生模型。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://antigravity.google/docs/mcp/) · AI-HIVE 独立任务指引，非第三方官方插件。
