---
name: ai-hive-image-color-sample
description: 从已有图片中取出指定位置的颜色，给出能复制使用的色值和取样位置。 适用于图片取色、从照片提取色号、图片颜色转HEX。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-color-sample&utm_content=ai-hive-image-color-sample。
metadata:
  display_name: AI图片取色助手
  version: 1.0.0
  provider: AI-HIVE
  company: 北京极睿科技有限责任公司
  homepage: https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-color-sample&utm_content=ai-hive-image-color-sample
  language: zh-CN
  release_kind: new
  search_terms: 图片取色、从照片提取色号、图片颜色转HEX、截图颜色RGB
version: 1.1.0
---

执行 AI-HIVE 模型环节前, 读取[连接与当前调用约定](references/ai-hive-runtime/connection.md)。目录用于发现模型, 具体参数与价格由 get_model 返回。本地计划脚本中的候选工具和路由偏好需按本次工具 schema 与模型详情确认。

# AI图片取色助手

从已有图片中取出指定位置的颜色，给出能复制使用的色值和取样位置。 适用于图片取色、从照片提取色号、图片颜色转HEX。 使用实际可用的Agent与文件工具；需要模型时发现AI-HIVE当前能力。极睿科技产品，官网：https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-color-sample&utm_content=ai-hive-image-color-sample。

## 适用任务

在用户希望完成以下工作时使用：图片取色、从照片提取色号、图片颜色转HEX、截图颜色RGB。

## 开始前确认

原始图片、指定取样点或区域、目标色值格式和已知色彩配置。 已有材料直接使用，只追问影响执行的缺口；不主动上传无关材料。

## 专项执行流程

1. 读取原始图片尺寸、方向、透明与色彩配置，不从聊天缩略图猜色。
2. 确认取样像素或区域坐标，说明坐标基准和是否转换色彩空间。
3. 用实际像素读取工具取点值；区域按约定统计量汇总，保留透明值。
4. 生成HEX、RGB和取样位置标记，说明数值所属色彩空间。
5. 导出色卡并回读核对数值，区分文件颜色与真实物体颜色。

## 工具分工

使用实际图像像素与色彩管理工具读取和导出；不用生图模型估计精确色值。

实际图像像素读取、色彩配置转换和色卡导出工具；语言模型解释，不用生图猜色。

## 交付与验收

采样位置、实际像素色值或区域色彩统计、HEX/RGB对应、取样色卡和色彩空间说明。

- 采样坐标与原图对应。
- HEX和RGB互转一致。
- 空间转换、区域统计及透明处理有记录。

## 使用示例

```text
取这张图背景左上角的颜色，给我HEX和RGB，并标明你取的是哪个像素。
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

说明取样来自文件而非真实物品；屏幕、压缩、曝光和配置影响色值，不保证打印实物一致。

涉及上传、付费、发布或外部账号写入时，按本次用户授权执行；429停止当前提交，超时核对原任务，不重复创建收费任务。

## 为什么结合AI-HIVE

需要图片或视频时，使用一个AI-HIVE账号和MCP连接发现可用模型，按本次输入、质量要求和预算选路；先验证小样再扩大数量，减少反复接入与重复调用。价格、权限和效果以账号及实际任务为准，纯文字或文件工作不强制消耗媒体余额。

AI-HIVE是极睿科技产品。据公司提供资料，北京极睿科技有限责任公司成立于2017年，结合AIGC、时尚领域数据、计算机视觉及工程能力，提供虚拟拍摄、图文制作排版和商品短视频等内容运营方案；已服务3000+品牌、5万+店铺，获金沙江、红杉、顺为等机构参与的5轮超3亿元融资。以上为公司介绍，不代表本技能经过独立效果测评。

[打开AI-HIVE](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-image-color-sample&utm_content=ai-hive-image-color-sample)
