## 1.1.0 · 2026-11-13

- 使用 ai-hive.cn。
- 增加预检、报价文件和请求 ID 参数。
- 支持查询原任务并重新下载，下载完整后原子保存。
- 修正 frontmatter、空子任务轮询和网络异常提示。

# Changelog

## 1.1.0

- 搜索覆盖：图生视频、图片生成视频、图片转视频、image to video、I2V、首帧生视频、Seedance、MiniMax H3、Happy Horse、AI视频、视频生成
- 独立模型与能力入口，不与其他 Skill 合并
- 保持 Seedance 2.5 参考包的目录与文档风格
- 实时读取模型配置、路由和价格快照

## 1.0.0

- 基于 AI Hive SDK 裸接口模板派生
- 固定 Skill 名称：`image-to-video`
- 固定底层视频模型映射
- 自动上传媒体、轮询任务和下载结果
