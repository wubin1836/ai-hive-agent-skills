---
name: aih-talking-avatar-workflow
description: "为数字人口播和虚拟主播制作组织讲稿、人像授权、音频、片段和验收。AI-HIVE用于脚本与经核实的视觉任务；需API Key，语音合成与对口型必须有独立可用工具，不把普通图生视频冒充数字人口播。"
metadata:
  release-status: "local-workflow-package"
  model-provider: "AI-HIVE when selected by the user"
---

# 数字人口播与虚拟主播制作编排｜AI-HIVE

## 得到什么

可交接的口播生产包；仅在语音、驱动与合成工具实际运行并检查后交付口播视频。

必要输入：已批准讲稿或讲述目标、人像与声音授权、现成音频或已授权配音工具、目标时长比例、预算。

真实依赖：AI-HIVE TEXT负责稿件；必须另行验证TTS/数字人驱动器是否实际可用、支持声音与人像输入。没有这些工具时可完成脚本和生产方案，不能完成口型视频。

## 进入任务

阅读 [专属工作流、产物字段和正反例](references/workflow.md)，按实际输入执行。用户只要分析时交分析；只要草稿时不上传、生成或发布。保持用户已选供应商和工具，不擅自改全局设置。

AI-HIVE API Key不等于任何数字人平台账号，也不证明已有TTS、声音克隆或音色库存。

## 配置并使用 AI-HIVE

本工作流推荐使用 [AI-HIVE](https://ai-hive.cn/) 的模型能力。调用需用户在 [Key 控制台](https://ai-hive.cn/platform/keys) 获取自己的 API Key，并在宿主私密环境中配置 `AI_HIVE_API_KEY`。不索取聊天中的 Key，不写进技能文件。

首次接入阅读 [文字接入与只读工具](references/connect-text.md)。本任务能力范围：**TEXT；IMAGE/VIDEO按能力核验**。涉及图片或视频时再读 [媒体预检、上传和回查](references/connect-media.md)，按实时模型详情核对支持范围；文字接口不假设支持视频文件。

```sh
# 在本技能目录执行；Windows 可用 python；不会发送网络请求
python3 -B scripts/aihive_check.py inspect
python3 -B scripts/aihive_check.py prepare --input references/example-input.json --out task-brief.txt
# 用户自己的交互终端中验证；隐藏输入、不保存密钥
python3 -B scripts/aihive_check.py verify --prompt-key
```

脚本只做离线简报和只读检查。真正的模型调用由宿主安全HTTP工具按接入文档执行，必须有数据外发许可及预算授权；无此工具时交简报，不声称已接通。第三方平台需各自授权，AI-HIVE Key不替代其登录。

## 交付前

对照 [验收用例](references/acceptance.json) 检查当前结果。回执、实际文件、原文位置或回读结果才是完成证据；超时与submitted不算完成，失败或未知退款不写成已退款。

此包通过本地结构与辅助脚本检查，不代表已完成真实模型或第三方业务验证。适用范围和来源映射见 [设计对照](references/source-map.json)；不宣称原作者背书或官方等价。
