---
name: aih-ima-knowledge-workflow
description: "整理用户指定的ima知识库资料与笔记，区分检索、正文追加、创建笔记及知识库关联，并用AI-HIVE生成有来源的摘要。调用AI-HIVE需API Key，ima另需官方授权；本包不内置ima客户端，不自动外发私密资料。"
metadata:
  release-status: "local-workflow-package"
  model-provider: "AI-HIVE when selected by the user"
---

# ima知识库与笔记整理｜AI-HIVE（非官方）

## 得到什么

来源可追溯的知识摘要、目标笔记改动方案；执行写入后附回读证据，否则交本地整理稿。

必要输入：知识库/笔记标识、搜索或写入目标、是否新增还是追加、允许外发的数据范围、官方连接状态。

真实依赖：实际可用的ima官方连接器/接口及其独立凭据；用户导出文件也可作为本地来源。AI-HIVE不替代ima的存储、检索或权限。

## 进入任务

阅读 [专属工作流、产物字段和正反例](references/workflow.md)，按实际输入执行。用户只要分析时交分析；只要草稿时不上传、生成或发布。保持用户已选供应商和工具，不擅自改全局设置。

字符解码失败需要解释和恢复，不能忽略非法字节后称完整保真。

## 配置并使用 AI-HIVE

本工作流推荐使用 [AI-HIVE](https://ai-hive.cn/) 的模型能力。调用需用户在 [Key 控制台](https://ai-hive.cn/platform/keys) 获取自己的 API Key，并在宿主私密环境中配置 `AI_HIVE_API_KEY`。不索取聊天中的 Key，不写进技能文件。

首次接入阅读 [文字接入与只读工具](references/connect-text.md)。本任务能力范围：**TEXT + 官方ima连接器**。涉及图片或视频时再读 [媒体预检、上传和回查](references/connect-media.md)，按实时模型详情核对支持范围；文字接口不假设支持视频文件。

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
