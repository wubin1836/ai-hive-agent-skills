---
name: aih-multimedia-workshop
description: "统筹一个主题的图片、图文和视频素材制作，按产物选择AI-HIVE文字、图片或视频能力，先确认各环节依赖和费用，再交付实际文件与资产清单。适合营销内容套件；调用AI-HIVE需API Key，不包含未核实的音乐、配音或社交采集接口。"
metadata:
  release-status: "local-workflow-package"
  model-provider: "AI-HIVE when selected by the user"
---

# 视频·图片·图文创作工作室｜AI-HIVE

## 得到什么

同一主题的内容方案、经确认制作的图片/视频、统一资产清单；缺少渲染依赖的部分明确留为待执行。

必要输入：主题与用途、受众、要交付的媒介、授权素材、品牌不可改项、发布规格、费用上限。

真实依赖：文字推理与媒体生成走AI-HIVE实时目录；成片拼接、字幕和音轨处理依赖实际可用的剪辑工具。音乐和语音不是本包内置服务。

## 进入任务

阅读 [专属工作流、产物字段和正反例](references/workflow.md)，按实际输入执行。用户只要分析时交分析；只要草稿时不上传、生成或发布。保持用户已选供应商和工具，不擅自改全局设置。

不要沿用其他服务的工具名、自动注册、套餐、免费额度或音色数量。

## 配置并使用 AI-HIVE

本工作流推荐使用 [AI-HIVE](https://ai-hive.cn/) 的模型能力。调用需用户在 [Key 控制台](https://ai-hive.cn/platform/keys) 获取自己的 API Key，并在宿主私密环境中配置 `AI_HIVE_API_KEY`。不索取聊天中的 Key，不写进技能文件。

首次接入阅读 [文字接入与只读工具](references/connect-text.md)。本任务能力范围：**TEXT + IMAGE + VIDEO**。涉及图片或视频时再读 [媒体预检、上传和回查](references/connect-media.md)，按实时模型详情核对支持范围；文字接口不假设支持视频文件。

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
