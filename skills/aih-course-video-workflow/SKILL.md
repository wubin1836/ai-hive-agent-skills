---
name: aih-course-video-workflow
description: "将课程资料整理为教学目标、讲稿、页级分镜和课程视频制作计划，用AI-HIVE辅助讲稿与授权视觉素材。需API Key；数字人、配音、字幕和渲染依赖已验证的外部工具，不因有讲师照片就承诺自动生成课程视频。"
metadata:
  release-status: "local-workflow-package"
  model-provider: "AI-HIVE when selected by the user"
---

# 课程视频与数字人讲师编排｜AI-HIVE

## 得到什么

逐课讲稿、知识点/页面/镜头映射、练习与制作清单；有完整依赖并实际渲染后才交课程成片。

必要输入：课程材料与版权、目标学员、每课学习目标、目标时长、演示要求、讲师肖像声音授权、预算。

真实依赖：AI-HIVE TEXT及实际支持的视觉模型；课件读取、录屏、TTS、数字人驱动、字幕对齐与视频合成各需真实工具。可选择真实讲师录音，不强制数字人。

## 进入任务

阅读 [专属工作流、产物字段和正反例](references/workflow.md)，按实际输入执行。用户只要分析时交分析；只要草稿时不上传、生成或发布。保持用户已选供应商和工具，不擅自改全局设置。

默认把全部课程上传并克隆讲师声音，会超出用户只要整理课件的请求。

## 配置并使用 AI-HIVE

本工作流推荐使用 [AI-HIVE](https://ai-hive.cn/) 的模型能力。调用需用户在 [Key 控制台](https://ai-hive.cn/platform/keys) 获取自己的 API Key，并在宿主私密环境中配置 `AI_HIVE_API_KEY`。不索取聊天中的 Key，不写进技能文件。

首次接入阅读 [文字接入与只读工具](references/connect-text.md)。本任务能力范围：**TEXT；IMAGE/VIDEO与音频工具按实际能力**。涉及图片或视频时再读 [媒体预检、上传和回查](references/connect-media.md)，按实时模型详情核对支持范围；文字接口不假设支持视频文件。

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
