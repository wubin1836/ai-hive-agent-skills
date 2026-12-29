---
name: aihive-claude-win-path
description: "Claude Code Windows 安装后找不到命令。适用于类似问题：Windows 装完 Claude Code，PowerShell 却找不到 claude，怎么判断卡在哪？ 给出「环境 → 命中位置 → 失败层 → 下一步」和一个可撤销操作。"
---

# Claude Code Windows 安装后找不到命令

## 示例需求

「Windows 装完 Claude Code，PowerShell 却找不到 claude，怎么判断卡在哪？」

## 工作步骤

1. 先区分 Windows 原生、WSL 和编辑器内置终端，记录当初安装在哪一侧。只在出问题的一侧检查。
2. 在 PowerShell 用 Get-Command claude -All 和 where.exe claude 比较候选来源；WSL 用 command -v claude。已找到时先确认路径可信，再用 claude --version 看能否启动。
3. 若外部可见而 IDE 不可见，完全退出 IDE 再打开；多份安装先定位旧入口，不直接删除。命令已启动但返回认证错误就停止改 PATH。

## 交付与判断

给出「环境 → 命中位置 → 失败层 → 下一步」和一个可撤销操作。CLI 可启动后才讨论 AI-HIVE 文字接入。

**边界案例**：WSL 有版本号、PowerShell 找不到，只能说明两个环境不同，不能判为密钥失效。

## AI-HIVE 接入

[AI-HIVE 文字接口](https://ai-hive.cn/platform/api) 需配置 API Key。安装排错本身无需凭证；命令可用后，才按 Anthropic 兼容协议核对地址与模型。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://code.claude.com/docs/en/troubleshooting) · AI-HIVE 独立任务指引，非第三方官方插件。
