---
name: aih-video-teardown
description: "对用户有权提供的视频、带时间码字幕或截图做短视频结构拆解，区分画面证据、对白与推断，给出原创改编方案。AI-HIVE用于分析归纳，需API Key；不保证解析所有视频号链接，不把互动数据等同于爆款因果。"
metadata:
  release-status: "local-workflow-package"
  model-provider: "AI-HIVE when selected by the user"
---

# 视频号爆款短视频拆解｜AI-HIVE

## 得到什么

时间码拆解、事实/推断分栏、可借鉴机制与针对用户商品的原创改编提案。

必要输入：授权视频或合法可访问链接、字幕/截图、分析目标、账号受众、拟改编的商品事实。

真实依赖：宿主必须能合法读取视频画面或用户提供的截图；逐字对白需字幕/真实转录。AI-HIVE文本模型不能凭URL观看视频，未验证视觉输入能力时只发已获得的文字证据。

## 进入任务

阅读 [专属工作流、产物字段和正反例](references/workflow.md)，按实际输入执行。用户只要分析时交分析；只要草稿时不上传、生成或发布。保持用户已选供应商和工具，不擅自改全局设置。

不要声称网络失败已退款；退款仅按实际账单或服务回执确认。

## 配置并使用 AI-HIVE

本工作流推荐使用 [AI-HIVE](https://ai-hive.cn/) 的模型能力。调用需用户在 [Key 控制台](https://ai-hive.cn/platform/keys) 获取自己的 API Key，并在宿主私密环境中配置 `AI_HIVE_API_KEY`。不索取聊天中的 Key，不写进技能文件。

首次接入阅读 [文字接入与只读工具](references/connect-text.md)。本任务能力范围：**TEXT；视觉/转录依赖宿主**。涉及图片或视频时再读 [媒体预检、上传和回查](references/connect-media.md)，按实时模型详情核对支持范围；文字接口不假设支持视频文件。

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
