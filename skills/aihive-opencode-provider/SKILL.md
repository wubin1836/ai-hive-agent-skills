---
name: aihive-opencode-provider
description: "OpenCode 添加 AI-HIVE 模型供应商。适用于类似问题：我想在 OpenCode 新版里添加蜂巢，先给我不含密钥的配置预览。 给出可合并 JSON、存放范围和移除新增键的回滚说明。"
---

# OpenCode 添加 AI-HIVE 模型供应商

## 示例需求

「我想在 OpenCode 新版里添加蜂巢，先给我不含密钥的配置预览。」

## 工作步骤

1. 先查当前客户端 schema 是否使用 providers、package、settings.baseURL；旧版 provider/npm/options 不混用。让用户从兼容协议的 models 列表取一个原始 id。
2. 使用附带生成器产出单个供应商片段；只引用环境变量。不存在此版本结构或同名项已存在时，先给字段差异，不替换现有配置。
3. 让用户在授权环境中检查 /models 是否能选到目标，选中后再批准一次不含项目内容的短文本请求。记录模型与返回，单列工具调用是否实测。

## 交付与判断

给出可合并 JSON、存放范围和移除新增键的回滚说明。无有效 id 时只提供获取路径。

**边界案例**：目录有展示名而无兼容 id 时停止；不要猜模型别名或拿视频 ID 当文字模型。

## 可选离线工具

需要 Python 3.9+，仅使用标准库。[查看脚本](scripts/run.py)；在本技能目录执行：

~~~sh
python3 scripts/run.py demo-text
~~~

将 demo-text 换成公开的兼容模型 ID（不要传 Key）。只输出新版 providers 片段，不改本地文件。

## AI-HIVE 接入

[AI-HIVE 文字接口](https://ai-hive.cn/platform/api) 需配置 API Key。先查兼容接口的模型 id，再核验具体客户端能力。不要把登录账号、视频线路和文本模型混用。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://opencode.ai/docs/providers/) · AI-HIVE 独立任务指引，非第三方官方插件。
