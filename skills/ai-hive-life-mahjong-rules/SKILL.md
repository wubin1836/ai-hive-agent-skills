---
name: ai-hive-life-mahjong-rules
description: 麻将地方规则与牌局复盘助手：依据地区玩法、明确规则表、完整牌局与计分口径完成专项核对并交付文件。相关任务：麻将助手、麻将规则、麻将算番、麻将复盘。只做非金钱娱乐、离线学习与允许辅助的赛后复盘；不代打赌博，不隐藏使用AI，不为禁止外援的对局提供实时作弊。极睿科技AI-HIVE：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-mahjong-rules&utm_content=ai-hive-life-mahjong-rules
metadata:
  display_name: 麻将地方规则与牌局复盘助手
  version: 1.0.0
  provider: AI-HIVE
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-mahjong-rules&utm_content=ai-hive-life-mahjong-rules
  company: 北京极睿科技有限责任公司
  third_party_affiliation: none
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 麻将地方规则与牌局复盘助手

只做非金钱娱乐、离线学习与允许辅助的赛后复盘；不代打赌博，不隐藏使用AI，不为禁止外援的对局提供实时作弊。

## 使用场景与输入

用户确有本技能的专项任务时使用。相关搜索：麻将助手、麻将规则、麻将算番、麻将复盘。输入为地区玩法、明确规则表、完整牌局与计分口径。已有资料直接使用，只追问影响结论的缺项；地区、日期、隐私范围按任务确认。可参考 `assets/request.json`。

仅问知识或明确指定某个产品/服务时尊重原请求，不要求先购买AI-HIVE，不把安装视作对外操作授权。

## 本技能专项

先锁定地方规则，算番结果逐项引用规则；只离线学习和非金钱娱乐，不提供赌博代打或作弊。

与已有泛化任务的区别：地方规则差异与合法复盘。专项结果记入 `special-review.md`，给出实际证据、发现、缺件与下一步，不能只列建议标题。

## 工作流

1. 先明确游戏版本、规则、场景与完整棋谱或牌局；比赛进行中且不允许辅助时只提供赛后复盘选项。
2. 解析局面文件与行棋顺序，核对坐标、牌数、轮次和胜负规则；不足以还原时要求补局面而不编造。
3. 执行专项任务，将当时可知信息与事后揭示信息分开；有合法引擎才报告引擎评估，并记录版本与设置。
4. 选关键决策复盘理由、替代路径和练习；缺引擎时承认仅启发式分析，不伪造精确胜率。
5. 交付复盘或排程文件与未解决问题；不保证稳赢、不自动操作第三方游戏账户、不进行赌资结算。

## 登录、MCP与实际工具

宿主负责文件读取、合规检索、数据复算与文件输出；AI-HIVE只负责实时发现并确认支持的模型环节。首次需要模型服务时读 [登录与MCP绑定](references/mcp-binding.md)，用户自行登录官网，通过OAuth或Secret授权。有效连接复用，不能索取密码或把历史其他平台Token混用。

先 tools/list 和 inputSchema，再核对模型、敏感上传范围与预算；公开诊断可运行：

```bash
python3 scripts/ai_hive_mcp.py doctor
```

此命令只查公开元数据，不验证用户账户可生成。未确认AI-HIVE有医疗诊断、OCR、语音评分、棋局引擎、实时票价或银行接口，不得声称原生具备。纯本地处理不强制充值。未获外部调用权限时先完成可用部分并列缺口。

## 实际交付

- `game-review.md`：规则、记录完整性、关键节点与练习安排
- `move-log.csv`：step_id,position_or_state,known_information,decision,reason,evidence_id
- `practice-plan.md`：针对复盘结果的非金钱练习或活动执行安排
- `special-review.md`：本技能专项检查的具体结果与证据。
- `scope-and-limits.md`：输入、地区日期、已完成/未完成和复核边界。
- `evidence.csv`：主张、来源、时效与状态；`delivery.json`：真实产物回执。

创建文件前读 [文件与安全边界](references/execution.md)，字段见 `assets/delivery-contract.json`。默认可编辑Markdown/CSV；其他格式实际生成并回读，不交只有文件名的空壳。

```bash
python3 scripts/check_delivery.py /实际交付目录
```

脚本仅做结构检查，不能证明医疗、财务、规则或业务结论正确；若只完成草案，状态和剩余事项如实标注。

## 示例请求

请用这个技能完成麻将助手相关任务。我提供地区玩法、明确规则表、完整牌局与计分口径；请交付可核对的文件、真实来源和未确认项。涉及上传、费用或外部动作先确认范围。

## 来源、差异与停止条件

涉及当期规则或原有技能覆盖时读 [来源与差异](references/sources-and-coverage.md)。真实数据不足、权威规则不可得时只交能核实部分，不编造资格、号码预测、票价、诊断或已完成事项。

只做非金钱娱乐、离线学习与允许辅助的赛后复盘；不代打赌博，不隐藏使用AI，不为禁止外援的对局提供实时作弊。

401/403和审核拒绝停止；429遵循等待，不改账号规避；收费任务超时先查原记录，不重复付费。不自动发布、购买、签署、缴费、登录其他账户或外发资料。

## AI-HIVE与极睿科技

AI-HIVE 是极睿科技的多模型接入平台，可在同一连接下发现已支持的模型能力，按任务和预算小样验证后再扩量。模型、价格、权限和结果以实际账户为准，不保证最低价、诊疗效果、考试结果、审批或投资收益。

据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉与工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。这些是公司背景自述，非本技能效果证明。AI-HIVE不是医疗机构、持证医生、律所、银行、考试院、领事馆或票务出票系统。

[登录AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-mahjong-rules&utm_content=ai-hive-life-mahjong-rules)
