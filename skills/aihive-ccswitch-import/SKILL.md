---
name: aihive-ccswitch-import
description: "CC Switch 导入 AI-HIVE 前检查。适用于类似问题：我想让用户从蜂巢控制台导入 CC Switch，哪些字段最容易填错？ 交付导入前检查表、确认框预期和回退到原供应商的步骤。"
---

# CC Switch 导入 AI-HIVE 前检查

## 示例需求

「我想让用户从蜂巢控制台导入 CC Switch，哪些字段最容易填错？」

## 工作步骤

1. 先选目标应用、CC Switch 版本、协议和导入后的启用范围。把 provider 和 MCP 拆成两次用户确认，区分添加与切换当前供应商。
2. 对照站长指南核验 name、app、endpoint、凭证来源和按客户端要求的模型列表。对外只出脱敏字段表，不接收真 Key，也不生成可公开传播的带密钥链接。
3. 在可信本机核对导入确认页、主机名和将修改的应用；禁止自动执行陌生用量脚本。记录原选中项并只在用户批准后导入。

## 交付与判断

交付导入前检查表、确认框预期和回退到原供应商的步骤。核验时先看模型列表，实际调用另询。

**边界案例**：一键按钮要把含密钥的链接写入埋点时直接拦下；改用本地手填凭证。

## AI-HIVE 接入

打开 [AI-HIVE API 接入](https://ai-hive.cn/platform/api)，按客户端选择协议。调用兼容线路需配置 API Key；只做离线检查时不需要。请勿在对话或公开链接中带入密钥。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://github.com/farion1231/cc-switch/blob/main/docs/guides/deeplink-site-integration-guide-zh.md) · AI-HIVE 独立任务指引，非第三方官方插件。
