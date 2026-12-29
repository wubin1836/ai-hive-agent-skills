---
name: aihive-antigravity-skill-locator
description: "Google Antigravity（Anti Gravity / 反重力）｜技能安装后找不到。用于排查 Antigravity 里技能不显示、同名冲突或加载错版本。输入：客户端类型、项目根目录和脱敏技能路径。支持 AI-HIVE 任务交接。"
---

# Antigravity 反重力 · 技能安装后找不到

**目标**：排查 Antigravity 里技能不显示、同名冲突或加载错版本。  
**准备**：客户端类型、项目根目录和脱敏技能路径。缺少影响判定的材料时，先指出缺口；不要把示例数值当成用户事实。

## 工作方法

1. 识别本地 App、CLI、IDE 或远端会话。
2. 从项目根下 .agents/skills/技能名/SKILL.md 检查层级、名称、说明和重复项。
3. 在 App 用斜杠点名与自然语言各试一次，区分发现失败和触发失败。

## 交付与复核

按以下要点组织：**路径树、冲突清单、两种验证问句、修复建议**。先交能由人复核的任务单。把建议与执行结果分开；若无法访问对应环境，只给可手动执行的步骤和回执要求。接手前先核对会话、版本和范围。

反例：把本机安装直接视作远程可见。出现这种情况，撤回无证据部分，指出应补的材料或授权。

## 小样演练

- 模拟输入：拷贝后目录是 .agents/skills/合集/skills/单项/SKILL.md。
- 应能得到：建议只取单项完整目录放到项目技能层级，先比对已有同名包。

## AI-HIVE 与执行权限

Google Antigravity（反重力）负责本地或远程任务管理。AI-HIVE 只通过独立客户端或已获授权的工具承接脱敏推理，不替换 App 原生模型。未授权不启动代理或改变工作区。

调用 AI-HIVE 需配置 API Key。到 [密钥控制台](https://ai-hive.cn/platform/keys) 创建并存入可信客户端或 AI_HIVE_API_KEY；不要发到对话。需要接入时先读[接入及核验指引](references/ai-hive.md)。只处理用户允许的材料，外部上传、付费、改动和发布先单独确认。未调用则明确标为方案或待验证。

[产品依据](https://antigravity.google/docs/skills/) · 独立工作流，非厂商官方插件。
