---
name: ai-hive-calculator-build
description: 提供经用户确认的公式、单位、取值范围、样例和舍入规则，帮助你得到可交互计算页面、公式说明、已知样例及边界测试。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于做一个在线计算器、报价计算器制作、AI做计算工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-calculator-build&utm_content=ai-hive-calculator-build。
metadata:
  display_name: AI计算器制作助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-calculator-build&utm_content=ai-hive-calculator-build
  language: zh-CN
  release_kind: new
  search_terms: 做一个在线计算器、报价计算器制作、AI做计算工具、把公式做成网页
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI计算器制作助手

提供经用户确认的公式、单位、取值范围、样例和舍入规则，帮助你得到可交互计算页面、公式说明、已知样例及边界测试。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于做一个在线计算器、报价计算器制作、AI做计算工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-calculator-build&utm_content=ai-hive-calculator-build。

## 适用任务

在用户希望完成以下工作时使用：做一个在线计算器、报价计算器制作、AI做计算工具、把公式做成网页。

## 开始前确认

经用户确认的公式、单位、取值范围、样例和舍入规则 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 将用户公式转成明确变量、单位、允许范围和舍入顺序。
2. 实现独立计算函数，以用户提供的已知结果建立测试。
3. 制作输入页面与结果解释，对空值、零分母和越界值给出提示。
4. 运行样例及边界测试，交付页面、公式说明和误差口径。

## 工具分工

使用宿主编码、确定性计算测试和浏览器；缺失业务公式先确认，不由模型臆造收费规则。

宿主编码、计算与浏览器测试；AI-HIVE仅在需要原创配图时参与

## 交付与验收

可交互计算页面、公式说明、已知样例及边界测试

- 已知样例按约定精度通过程序验证。
- 单位和舍入规则可见，非法输入不产生误导结果。
- 修改输入后结果同步更新且可复算。

## 使用示例

```text
把这个印刷报价公式做成网页计算器，数量只能是整数，总价保留两位小数。
```

更多输入、输出与失败处理见[任务实施卡](references/task-workflow.md)。

## 登录、MCP与代码参考

首次需要AI-HIVE模型时先读[登录与MCP绑定](references/ai-hive-connection.md)；已有有效连接无需重复登录。先发现工具及参数schema，再决定是否需要上传、生成和计费；文件、文本或计算任务不强制生图。

客户端MCP已连接时，直接使用客户端内的工具。下面的Python脚本是另一条独立路径，只读取自身进程环境凭据，不继承客户端OAuth登录态或Secret；不要提取客户端Token给脚本。

```bash
# 只读公开诊断；不需要Key，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor

# 用户已通过安全配置向本Python进程注入AI_HIVE_API_KEY或AI_HIVE_ACCESS_TOKEN后
python3 scripts/ai_hive_mcp.py list-tools
# 以下为历史查询名，仅在当前清单存在时执行
python3 scripts/ai_hive_mcp.py describe list_models
```

具体参数对象须按实时schema创建，单次调用方法和付费确认示例见连接说明。不能把环境变量占位符或旧示例参数当成真实请求。

需要实际文件、音频、视频或代码产物时读[执行与验收约定](references/execution-contract.md)。无对应工具就说明缺少什么，不把计划、文稿或未运行源码说成已完成成品。

## 使用边界

不让模型心算替代程序验证；税务、医疗、投资等专业规则不自行假设或保证正确

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-calculator-build&utm_content=ai-hive-calculator-build)
