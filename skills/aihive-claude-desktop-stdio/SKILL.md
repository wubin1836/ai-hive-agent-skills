---
name: aihive-claude-desktop-stdio
description: "Claude Desktop 本地 MCP 启动排查。适用于类似问题：终端能跑，Claude Desktop 里蜂巢服务一打开就断开。 返回失败阶段、一个最小修改片段及撤销办法。"
---

# Claude Desktop 本地 MCP 启动排查

## 示例需求

「终端能跑，Claude Desktop 里蜂巢服务一打开就断开。」

## 工作步骤

1. 收集系统、桌面端版本和第一条脱敏错误；区分进程未创建、创建即退出、握手后工具调用失败。
2. 对照桌面启动环境能否解析 node 和 npx、工作目录、命令与参数是否拆开、所需变量是否存在。只列缺失项，勿打印环境。
3. 若握手报解析错误，核对是否把普通日志写入标准输出；若启动已成功且后续报 401，停在凭证检查，不改执行路径。

## 交付与判断

返回失败阶段、一个最小修改片段及撤销办法。以客户端显示工具列表和一次授权的只读查询为两个验收点。

**边界案例**：spawn npx ENOENT 先查可执行路径；增加调用超时时间解决不了文件不存在。

## AI-HIVE 接入

如需让客户端调用蜂巢工具，打开 [AI-HIVE MCP](https://ai-hive.cn/platform/mcp)，在受支持的客户端配置独立 MCP 密钥；API Key 不能替代 MCP 密钥。先验证只读查询，不改变原生模型。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://modelcontextprotocol.io/docs/develop/connect-local-servers) · AI-HIVE 独立任务指引，非第三方官方插件。
