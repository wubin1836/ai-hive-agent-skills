---
name: aihive-api-base-doctor
description: "AI-HIVE Base URL 与双重 v1 离线检查。适用于类似问题：我的 Claude Code 请求地址末尾有两次 v1，是不是配错接口了？ 交付预期地址、差异类型和一个验证动作；本地匹配只证明格式，不证明服务可用。"
---

# AI-HIVE Base URL 与双重 v1 离线检查

## 示例需求

「我的 Claude Code 请求地址末尾有两次 v1，是不是配错接口了？」

## 工作步骤

1. 先区分 SDK 输入框期待基础地址还是完整 URL，记录协议和拼接行为。仅传不含凭证、查询、私有主机名的蜂巢基础地址。
2. 用脚本按 openai、responses、anthropic 或 hive 比对规范路径。区分重复版本、误填操作路径、错误主机与协议错配。
3. 先出修改预览，在当前配置副本核对最终请求路径。若路径正确再查模型和权限；不要用反复付费试错验证。

## 交付与判断

交付预期地址、差异类型和一个验证动作；本地匹配只证明格式，不证明服务可用。

**边界案例**：Anthropic SDK 自动追加 /v1/messages 时若基础地址自带 /v1，先修前缀而非换密钥。

## 可选离线工具

需要 Python 3.9+，仅使用标准库。[查看脚本](scripts/run.py)；在本技能目录执行：

~~~sh
python3 scripts/run.py anthropic https://ai-hive.cn/api/openapi/native/v1
~~~

第一个参数也可用 openai、responses 或 hive。示例预期 double-version；match 表示基础地址一致。不要传含凭据的链接。

## AI-HIVE 接入

打开 [AI-HIVE API 接入](https://ai-hive.cn/platform/api)，按客户端选择协议。调用兼容线路需配置 API Key；只做离线检查时不需要。请勿在对话或公开链接中带入密钥。 需要配置或实际调用时再阅读[对应接入步骤](references/ai-hive.md)。

仅按用户要求处理已授权材料。改动配置、跨端上传、付费或对外发布前分别确认。未获得实际回执时，标明是方案或模拟。

[核对入口](https://ai-hive.cn/api-guide.md) · AI-HIVE 独立任务指引，非第三方官方插件。
