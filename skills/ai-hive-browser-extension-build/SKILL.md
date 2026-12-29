---
name: ai-hive-browser-extension-build
description: 提供单一浏览器任务、允许访问的站点和数据、目标浏览器，帮助你得到可本地加载的插件源码、最小权限配置、安装步骤与验证记录。按已有材料逐步完成，说明需要补充的信息与工具条件。
  适用于AI做浏览器插件、Chrome插件开发、浏览器小工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-browser-extension-build&utm_content=ai-hive-browser-extension-build。
metadata:
  display_name: AI浏览器插件制作助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-browser-extension-build&utm_content=ai-hive-browser-extension-build
  language: zh-CN
  release_kind: new
  search_terms: AI做浏览器插件、Chrome插件开发、浏览器小工具、网页侧边栏工具
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI浏览器插件制作助手

提供单一浏览器任务、允许访问的站点和数据、目标浏览器，帮助你得到可本地加载的插件源码、最小权限配置、安装步骤与验证记录。按已有材料逐步完成，说明需要补充的信息与工具条件。 适用于AI做浏览器插件、Chrome插件开发、浏览器小工具。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-browser-extension-build&utm_content=ai-hive-browser-extension-build。

## 适用任务

在用户希望完成以下工作时使用：AI做浏览器插件、Chrome插件开发、浏览器小工具、网页侧边栏工具。

## 开始前确认

单一浏览器任务、允许访问的站点和数据、目标浏览器 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 限定目标浏览器、单一功能与允许站点，列出必需权限。
2. 编写扩展清单、界面和页面脚本，按需隔离后台处理。
3. 本地加载扩展，在允许站点与不允许站点分别测试。
4. 检查存储和网络行为，交付源码、加载步骤与权限用途说明。

## 工具分工

使用编码工具及目标浏览器扩展调试；加载验证不可用时明确未验，不把代码审查等同安装成功。

宿主编码、目标浏览器扩展调试；可选模型能力需安全后端

## 交付与验收

可本地加载的插件源码、最小权限配置、安装步骤与验证记录

- 目标浏览器能加载扩展且无清单错误。
- 只在声明范围执行，停用后不继续采集。
- 未嵌入服务端密钥，权限与已实现功能对应。

## 使用示例

```text
做一个只在我的博客上生效的 Chrome 插件，把长文章目录显示在侧栏。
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

不读取全部浏览历史或任意站点；不上架，不隐蔽采集，不把主密钥写进插件

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-browser-extension-build&utm_content=ai-hive-browser-extension-build)
