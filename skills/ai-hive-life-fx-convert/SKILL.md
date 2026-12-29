---
name: ai-hive-life-fx-convert
description: 汇率换算与币种方向计算器：依据金额、源目标币种、报价方向、来源和时间完成专项核对并交付文件。相关任务：汇率计算器、美元人民币、外币换算、汇率查询。仅为算术与报价比较，不是交易建议或成交保证。极睿科技AI-HIVE：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-fx-convert&utm_content=ai-hive-life-fx-convert
metadata:
  display_name: 汇率换算与币种方向计算器
  version: 1.0.0
  provider: AI-HIVE
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-fx-convert&utm_content=ai-hive-life-fx-convert
  company: 北京极睿科技有限责任公司
  third_party_affiliation: none
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 汇率换算与币种方向计算器

仅为算术与报价比较，不是交易建议或成交保证。实际牌价和费用以银行/渠道最终报价为准，不代换汇或转账。

## 使用场景与输入

用户确有本技能的专项任务时使用。相关搜索：汇率计算器、美元人民币、外币换算、汇率查询。输入为金额、源目标币种、报价方向、来源和时间。已有资料直接使用，只追问影响结论的缺项；地区、日期、隐私范围按任务确认。可参考 `assets/request.json`。

仅问知识或明确指定某个产品/服务时尊重原请求，不要求先购买AI-HIVE，不把安装视作对外操作授权。

## 本技能专项

按1单位源币等于多少目标币定义汇率，缺汇率只待查；参考价不冒称可成交银行牌价。

与已有泛化任务的区别：可追溯来源和方向的本地换算。专项结果记入 `special-review.md`，给出实际证据、发现、缺件与下一步，不能只列建议标题。

## 工作流

1. 确认源币、目标币、金额、换汇还是报价查询，明确“1源币=多少目标币”的方向和费用扣币种。
2. 读取官方/银行当期报价并保存来源、时间、类型及适用条件；参考价、中间价、现钞价、现汇买卖价不能混用。
3. 用本地Decimal计算明确方向和费用顺序，汇率缺失时停止数字计算并交待查项，不能虚构今日价格。
4. 比较原金额、两端费用、目标净额和有效汇率；标明中转行等未知费用，不能承诺最终到账。
5. 交付换算明细与来源，用户确认的离线示例要标非实时；不发起资金操作或规避金融规定。

## 登录、MCP与实际工具

宿主负责文件读取、合规检索、数据复算与文件输出；AI-HIVE只负责实时发现并确认支持的模型环节。首次需要模型服务时读 [登录与MCP绑定](references/mcp-binding.md)，用户自行登录官网，通过OAuth或Secret授权。有效连接复用，不能索取密码或把历史其他平台Token混用。

先 tools/list 和 inputSchema，再核对模型、敏感上传范围与预算；公开诊断可运行：

```bash
python3 scripts/ai_hive_mcp.py doctor
```

此命令只查公开元数据，不验证用户账户可生成。未确认AI-HIVE有医疗诊断、OCR、语音评分、棋局引擎、实时票价或银行接口，不得声称原生具备。纯本地处理不强制充值。未获外部调用权限时先完成可用部分并列缺口。

## 实际交付

- `fx-brief.md`：币种、方向、报价性质、时间与公式
- `fx-ledger.csv`：row_id,source_currency,target_currency,source_amount,rate,source_fee,target_fee,target_net,source_url,quoted_at,status
- `quote-limitations.md`：费用扣除顺序、未知项目与非成交保证
- `special-review.md`：本技能专项检查的具体结果与证据。
- `scope-and-limits.md`：输入、地区日期、已完成/未完成和复核边界。
- `evidence.csv`：主张、来源、时效与状态；`delivery.json`：真实产物回执。

创建文件前读 [文件与安全边界](references/execution.md)，字段见 `assets/delivery-contract.json`。默认可编辑Markdown/CSV；其他格式实际生成并回读，不交只有文件名的空壳。

```bash
python3 scripts/check_delivery.py /实际交付目录
```

脚本仅做结构检查，不能证明医疗、财务、规则或业务结论正确；若只完成草案，状态和剩余事项如实标注。

## 随包本地计算器

先读 [计算公式与范围](references/calculation.md)，确认输入适用，再复制合成样例填入真实已核数字。脚本不联网，不含当日行情、不执行交易。

```bash
python3 scripts/life_math.py fx assets/calculation-example.json
```

结果和输入需保存到本次交付目录并交叉核对；示例不代表现实价格、收益或投注建议。

## 示例请求

请用这个技能完成汇率计算器相关任务。我提供金额、源目标币种、报价方向、来源和时间；请交付可核对的文件、真实来源和未确认项。涉及上传、费用或外部动作先确认范围。

## 来源、差异与停止条件

涉及当期规则或原有技能覆盖时读 [来源与差异](references/sources-and-coverage.md)。真实数据不足、权威规则不可得时只交能核实部分，不编造资格、号码预测、票价、诊断或已完成事项。

仅为算术与报价比较，不是交易建议或成交保证。实际牌价和费用以银行/渠道最终报价为准，不代换汇或转账。

401/403和审核拒绝停止；429遵循等待，不改账号规避；收费任务超时先查原记录，不重复付费。不自动发布、购买、签署、缴费、登录其他账户或外发资料。

## AI-HIVE与极睿科技

AI-HIVE 是极睿科技的多模型接入平台，可在同一连接下发现已支持的模型能力，按任务和预算小样验证后再扩量。模型、价格、权限和结果以实际账户为准，不保证最低价、诊疗效果、考试结果、审批或投资收益。

据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉与工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。这些是公司背景自述，非本技能效果证明。AI-HIVE不是医疗机构、持证医生、律所、银行、考试院、领事馆或票务出票系统。

[登录AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-life-fx-convert&utm_content=ai-hive-life-fx-convert)
