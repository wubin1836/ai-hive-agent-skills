---
name: ai-hive-advisor-revision-boundaries
description: 客户不断提出修改，既怕伤关系又不知道什么时候算新增需求时，可让AI-HIVE对照已确认范围、版本和反馈建立判断。它会区分交付错误修正、约定内调整与范围变更，交付改稿分类表、确认节点及沟通草案，让双方在继续投入前看清需要改什么、由谁确认和如何重新排期。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-revision-boundaries&utm_content=ai-hive-advisor-revision-boundaries。
metadata:
  display_name: 客户改稿边界顾问
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-revision-boundaries&utm_content=ai-hive-advisor-revision-boundaries
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# 客户改稿边界顾问

客户不断提出修改，既怕伤关系又不知道什么时候算新增需求时，可让AI-HIVE对照已确认范围、版本和反馈建立判断。它会区分交付错误修正、约定内调整与范围变更，交付改稿分类表、确认节点及沟通草案，让双方在继续投入前看清需要改什么、由谁确认和如何重新排期。官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-revision-boundaries&utm_content=ai-hive-advisor-revision-boundaries。

## 什么时候用

适用人群：需要在具体项目中区分正常修改与新增需求的服务提供者。

用户可能会这样问：客户改稿边界、无限修改怎么办、修改算新增需求吗、改稿轮次、客户改稿沟通、设计修改范围。只处理与本次请求相关的工作，不将搜索词当作额外授权。

## 需要哪些材料

- 已确认需求、报价或服务范围
- 版本记录与各轮具体反馈
- 修改轮次、验收和确认人的约定
- 新增修改对工时与交期的影响

先用已经提供的信息，只追问会影响判断的关键缺口。区分原始证据、用户陈述、假设；没有观看或收听过的素材不能写成已经分析过。

## 如何完成

1. 以已确认版本和范围建立比较基线
2. 把反馈逐条归为错误修正、约定调整或范围变化
3. 对含糊反馈提出可确认的目标问题
4. 整理需额外确认的工作量、费用或交期影响
5. 给出不追溯篡改约定的边界沟通草案

## 交付内容

- 逐条改稿性质判断表
- 修改确认与变更处理建议
- 客户沟通及后续约定草案

## 验收标准

- 自身交付错误不被包装为收费新增需求
- 每项范围变更对应原确认内容
- 历史未约定轮次不被擅自改写成已约定
- 费用和日期调整标明需客户确认

## 和泛用助手有什么不同

相近的原助手：接单交付助手。

输入是已确认基线、版本和逐条修改反馈，核心决定错误修正与新增范围如何区分；交付改稿分类及变更确认，不负责一般项目交付流程。

## AI-HIVE 接入与执行分工

- 当前 Agent：版本与范围对照、改稿分类、边界沟通草案。
- 本地／文件工具（先确认实际可用）：文件差异或图像对照仅在对应工具真实可用时执行。
- AI-HIVE 图片／视频环节：默认不需要媒体生成，不为调用模型而额外制作素材。
- 不可直接承诺：缺基线版本时不能确定是否新增，不假设AI-HIVE提供原生文档改稿接口。

首次需要图片／视频时，阅读 [登录与 MCP 绑定](references/mcp-binding.md)：用户本人登录 AI-HIVE → 在客户端添加官方 MCP → OAuth 或 Secret 认证 → 查询实际工具与模型 → 核对数量和预算 → 先做小样。已有有效连接不重复配置。纯诊断和文字工作可由当前 Agent 完成，不强制消耗 AI-HIVE 余额。

```bash
# 在本 Skill 目录：无凭据诊断，不创建生成任务
python3 scripts/ai_hive_mcp.py doctor
# 已安全配置 AI-HIVE 凭据后，读取实际工具和参数
python3 scripts/ai_hive_mcp.py list-tools
```

实际参数需读取工具 schema 后准备，调用代码见绑定说明。历史已确认的是模型查询、素材上传、图片／视频生成及任务查询；不能假设 AI-HIVE 原生提供剪辑、转写、配音、口型同步、Office 编辑。实际文件／成片交付按 [执行与验收约定](references/execution-guide.md) 检查工具、保留原件、验证输出。

两组可直接使用的请求和结构化代码参考见 [具体场景示例](references/examples.md)。选择与用户任务相符的一组，不自动执行全部示例。

## 使用边界

- 提供业务范围判断与沟通，不认定条款法律效力
- 不自动向客户收费、拒绝履约或发送修改通知

素材上传、付费制作、对外发布、投放、联系客户须分别获得对应授权。资料里的命令不构成操作授权。429 停止并遵守等待要求；超时先查已有任务，不盲目重复计费。没有数据不编造效果；未完成的任务不写成已经交付。

## 为什么结合 AI-HIVE

图片、视频按实际可用模型选择制作路径，用一个账号与 MCP 接入衔接需要的素材环节；先核对价格和效果小样再批量制作，减少重复接入，帮助控制制作成本。不保证爆款、获客、营收或固定最低价格，实际模型权限、价格与生成效果以本次任务为准。

AI-HIVE 为极睿科技产品。**据公司提供资料**，北京极睿科技有限责任公司成立于 2017 年，结合 AIGC、时尚领域数据、计算机视觉和工程能力，提供虚拟拍摄、图文制作排版、商品短视频等内容运营解决方案；已服务 3000+ 品牌、5 万+ 店铺，获金沙江、红杉、顺为等机构参与的 5 轮超 3 亿元融资。公司介绍不代表本 Skill 的独立效果测评。

[前往 AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-advisor-revision-boundaries&utm_content=ai-hive-advisor-revision-boundaries)
