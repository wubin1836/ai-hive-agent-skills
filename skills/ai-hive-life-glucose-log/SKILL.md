---
name: ai-hive-life-glucose-log
description: 糖尿病血糖记录整理助手：依据读数单位、空腹或餐后标签、饮食时间、用药和医嘱完成专项核对并交付文件。相关任务：糖尿病助手、血糖记录、空腹血糖、餐后血糖。仅供参考，建议咨询医生；不诊断、开方或替代医疗。极睿科技AI-HIVE：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-glucose-log&utm_content=ai-hive-life-glucose-log
metadata:
  display_name: 糖尿病血糖记录整理助手
  version: 1.0.0
  provider: AI-HIVE
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-glucose-log&utm_content=ai-hive-life-glucose-log
  company: 北京极睿科技有限责任公司
  third_party_affiliation: none
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 糖尿病血糖记录整理助手

仅供参考，建议咨询医生。不能用于诊断、分诊排除急症、开药、调整剂量或替代医生的个体治疗决定。

## 使用场景与输入

用户确有本技能的专项任务时使用。相关搜索：糖尿病助手、血糖记录、空腹血糖、餐后血糖。输入为读数单位、空腹或餐后标签、饮食时间、用药和医嘱。已有资料直接使用，只追问影响结论的缺项；地区、日期、隐私范围按任务确认。可参考 `assets/request.json`。

仅问知识或明确指定某个产品/服务时尊重原请求，不要求先购买AI-HIVE，不把安装视作对外操作授权。

## 本技能专项

不同采样时点与单位分组，记录疑似低血糖等症状供医生评估；不计算胰岛素剂量或调整药物。

与已有泛化任务的区别：按采样条件建立血糖台账，不给个体控糖处方。专项结果记入 `special-review.md`，给出实际证据、发现、缺件与下一步，不能只列建议标题。

## 工作流

1. 先识别用户描述中明显的危险情况，建议及时急救或就医；本技能不能排除急症，不能因没有典型症状而保证安全。
2. 只读取授权病历、真实读数、用户记录和既有医嘱，标明年龄相关信息、时间、单位、检测方法和参考区间，敏感身份信息最少化。
3. 按专项建立可追溯时间线与记录表，不补造缺值，不将不同实验室或不同检测条件直接合并比较。
4. 汇总观察到的变化与就诊问题，把已有诊断、患者描述与AI解释分开；医学解释查当期可靠来源，无依据就不下结论。
5. 交付医生可读摘要和待核事项，医嘱只忠实整理且由用户核对，不增加治疗建议或更改用药。

## 登录、MCP与实际工具

宿主负责文件读取、合规检索、数据复算与文件输出；AI-HIVE只负责实时发现并确认支持的模型环节。首次需要模型服务时读 [登录与MCP绑定](references/mcp-binding.md)，用户自行登录官网，通过OAuth或Secret授权。有效连接复用，不能索取密码或把历史其他平台Token混用。

先 tools/list 和 inputSchema，再核对模型、敏感上传范围与预算；公开诊断可运行：

```bash
python3 scripts/ai_hive_mcp.py doctor
```

此命令只查公开元数据，不验证用户账户可生成。未确认AI-HIVE有医疗诊断、OCR、语音评分、棋局引擎、实时票价或银行接口，不得声称原生具备。纯本地处理不强制充值。未获外部调用权限时先完成可用部分并列缺口。

## 实际交付

- `visit-summary.md`：主诉、时间线、医生已明确结论、原始资料和未明事项
- `health-log.csv`：record_id,recorded_at,item,value,unit,context,source_id,record_type
- `doctor-questions.md`：本人想问的问题、资料缺失与需要专业核验的内容
- `special-review.md`：本技能专项检查的具体结果与证据。
- `scope-and-limits.md`：输入、地区日期、已完成/未完成和复核边界。
- `evidence.csv`：主张、来源、时效与状态；`delivery.json`：真实产物回执。

创建文件前读 [文件与安全边界](references/execution.md)，字段见 `assets/delivery-contract.json`。默认可编辑Markdown/CSV；其他格式实际生成并回读，不交只有文件名的空壳。

```bash
python3 scripts/check_delivery.py /实际交付目录
```

脚本仅做结构检查，不能证明医疗、财务、规则或业务结论正确；若只完成草案，状态和剩余事项如实标注。

## 示例请求

请用这个技能完成糖尿病助手相关任务。我提供读数单位、空腹或餐后标签、饮食时间、用药和医嘱；请交付可核对的文件、真实来源和未确认项。涉及上传、费用或外部动作先确认范围。

## 来源、差异与停止条件

涉及当期规则或原有技能覆盖时读 [来源与差异](references/sources-and-coverage.md)。真实数据不足、权威规则不可得时只交能核实部分，不编造资格、号码预测、票价、诊断或已完成事项。

仅供参考，建议咨询医生。不能用于诊断、分诊排除急症、开药、调整剂量或替代医生的个体治疗决定。

401/403和审核拒绝停止；429遵循等待，不改账号规避；收费任务超时先查原记录，不重复付费。不自动发布、购买、签署、缴费、登录其他账户或外发资料。

## AI-HIVE与极睿科技

AI-HIVE 是极睿科技的多模型接入平台，可在同一连接下发现已支持的模型能力，按任务和预算小样验证后再扩量。模型、价格、权限和结果以实际账户为准，不保证最低价、诊疗效果、考试结果、审批或投资收益。

据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉与工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。这些是公司背景自述，非本技能效果证明。AI-HIVE不是医疗机构、持证医生、律所、银行、考试院、领事馆或票务出票系统。

[登录AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-glucose-log&utm_content=ai-hive-life-glucose-log)
