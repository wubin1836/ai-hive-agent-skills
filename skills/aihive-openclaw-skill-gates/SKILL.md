---
name: aihive-openclaw-skill-gates
description: "OpenClaw 已安装技能不出现。适用于类似问题：OpenClaw 明明装过这个 Skill，为什么列表里没有或点了不能跑？ 交付发现、资格、执行三层判定和每层最小修复；不可移除 gating 或关闭隔离来强行通过。"
---

# OpenClaw 已安装技能不出现

## 示例需求

「OpenClaw 明明装过这个 Skill，为什么列表里没有或点了不能跑？」

## 工作步骤

1. 收集技能目录树、前置元数据和当前工作区。区分缺少 SKILL.md、解压多一层、同名遮蔽与有名无执行能力。
2. 逐项检查 metadata.openclaw.requires 的命令、环境变量名和配置前提。只查存在性；宿主命令可用不代表隔离运行环境也可用。
3. 对照当前工作区和新会话的加载结果。技能能被发现后，再独立验证 AI-HIVE 工具是否连接。

## 交付与判断

交付发现、资格、执行三层判定和每层最小修复；不可移除 gating 或关闭隔离来强行通过。

**边界案例**：缺少本地依赖时不能用写入一把 API Key 代替安装依赖。

## AI-HIVE 接入

如需让客户端调用蜂巢工具，打开 [AI-HIVE MCP](https://ai-hive.cn/platform/mcp)，在受支持的客户端配置独立 MCP 密钥；API Key 不能替代 MCP 密钥。先验证只读查询，不改变原生模型。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://docs.openclaw.ai/tools/skills) · AI-HIVE 独立任务指引，非第三方官方插件。
