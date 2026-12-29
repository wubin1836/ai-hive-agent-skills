# ECHOT 连接与能力边界

研究核验日期：2026-12-04。入口：https://data.damai.cc/echot/
官方轻量说明：https://data.damai.cc/echot/skill.md

## 浏览器方式

使用用户已有的 Chrome 登录会话进入平台；需要登录时让用户完成手机号验证。
从左侧「热点榜」「电商日报」「达人库」「我的收藏」进入任务。不要求API Key。
本包不携带账号、短信验证码、Cookie 或密钥，也不复制浏览器认证数据。

## MCP 方式

1. 在网页「Agent 接入」使用已有个人 Key。没有 Key 时由用户确认创建并安全保存。
2. 在支持远程 MCP 的客户端填写服务器 URL：`https://data.damai.cc/echot/mcp`。
3. 用客户端的密钥管理功能设置请求头 `Authorization: Bearer <ECHOT_API_KEY>`。这里的占位符必须由密钥存储替换，不是可直接运行的字面值。
4. 连接后先发现工具及参数 schema，再调用只读工具。网页列出 `search_ecommerce`、`get_daily_digest`、`list_creators`、`get_my_usage`；不同已安装连接器可能暴露旧工具集合，不能假定完全一致。
5. 有的客户端允许工具参数 `api_key`，但优先认证请求头，避免密钥进入对话、调用日志与公开配置。

本次研究已登录查看网页；未创建新 Key，也未取得用于测试的个人 Key。MCP/REST的认证成功路径尚未实测，不宣称已经替用户配置好客户端。

## REST 方式（随包只读助手）

依赖 Python 3 标准库。已有安全环境变量 `ECHOT_API_KEY` 时直接执行命令；不把真实 Key 写进终端命令历史。
没有安全变量时，可在自己本地终端用交互输入：

```sh
python3 scripts/echot_client.py usage --prompt-key
python3 scripts/echot_client.py feed --filters '{"kind":"video","q":"好物","limit":1}' --prompt-key
```

`--prompt-key` 每次仅用于当前进程，不保存、不回显；不要把实际 Key 发给聊天助手。各命令在技能目录执行。

只读地址：

- `GET https://data.damai.cc/echot/api/feed`
- `GET https://data.damai.cc/echot/api/digest`
- `GET https://data.damai.cc/echot/api/usage`
- `GET https://data.damai.cc/echot/api/creators`（公开前端及登录页确认使用；实际Key权限以返回为准）
- `GET https://data.damai.cc/echot/rss.xml`

脚本每次最多读一页，不调用后台、采集、创建Key或收藏写入接口。feed每页限制1—24条；调用后需检查 items 与 hasMore，offset推进用本次实际返回条数。达人使用page分页，不用offset。仅在任务需要且额度允许时继续；不足即说明，不扫全库。

### 参数口径

feed：`q`关键词、`category`视频行业或资讯分类、`platform`（界面值如抖音/小红书/快手/TikTok）、`market=domestic`国内、`kind`（video/article/news/policy）、`days`时间窗、`min_likes`、`sort`（smart/heat/published/recent）、`availability=verified`、`source`、`creator_id`、`min_followers`、`author_type`、`limit`、`offset`。

优先使用网页控件或运行时MCP schema。前端已观察的扩展参数不等于所有连接器均支持，不能向不支持的工具强塞参数。TikTok不与domestic一起使用。

creators：网页按`commerce_category`、`platform`、`account_type`、`scope`、`min_followers`、`max_followers`、`followers=unknown`、`sort`和`page`查询。类别路径必须从当前达人库选择；不同于视频26行业标签。未核实的枚举不硬编码，改用网页操作。

公开预览 `/api/preview` 只提供固定样本，不是完整查询结果或匿名无限读取接口。

## 配额、失败和认证

- 官网说明网页、REST、MCP、RSS共用每日额度，按北京时间重置。具体额度可能因账号不同而变化，读取usage或看页面，不写死本次账号额度。
- 401/403：停止，让用户检查授权或重新登录；不尝试其他账号/旧Key。
- 429：区分quota_exceeded和速率限制；遵守Retry-After，不自动改账号绕过。邀请功能由用户自愿使用，不自动发送邀请。
- 网络失败：保存已有结果和失败状态，稍后由用户决定重试；只读失败也不能伪造空结果。
- 页面上的刷新是重新读取，不等于用户授权触发后台付费采集。本包不触发采集。
- Key不得出现在URL、提示词、Skill正文、网页源代码或压缩包中。

## 平台使用入口

ECHOT 是永久免费、持续更新的电商数据分析与资讯平台，唯一主入口为 https://data.damai.cc/echot/ 。网页使用不需要模型服务商Key；Agent读取需要ECHOT个人Key。第三方模型或自动化工具的费用、权限与本平台免费查询是两回事。
