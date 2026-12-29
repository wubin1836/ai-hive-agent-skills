# 文字任务的 AI-HIVE 接入

获取密钥：[AI-HIVE Key 控制台](https://ai-hive.cn/platform/keys)。用户在宿主私密环境设置 `AI_HIVE_API_KEY`，不要在聊天中发送密钥，不改用户全局模型配置。

本包 `scripts/aihive_check.py` 只包含离线准备与只读 GET；不会生成媒体、扣模型调用费或配置第三方平台。Python 3.9+ 标准库即可。

```sh
# 以下命令在技能文件夹内运行；Windows 可用 python 替代 python3
python3 -B scripts/aihive_check.py inspect
# 在用户自己的交互终端隐藏输入 Key；不会保存
python3 -B scripts/aihive_check.py verify --prompt-key
python3 -B scripts/aihive_check.py models --type TEXT --prompt-key
python3 -B scripts/aihive_check.py detail --model '目录实际返回的ID' --prompt-key
# 离线准备任务简报，不上传，不生成，不覆盖已有文件
python3 -B scripts/aihive_check.py prepare --input references/example-input.json --out task-brief.txt
```

`inspect` 只能证明进程里有变量；`verify` 检查账户接口响应，不能证明某模型可用；目录/详情读取不等于付费任务成功。没有设置环境变量时，每次 `--prompt-key` 都重新隐蔽输入，脚本不保存它。宿主已有私密变量时可省略此参数。

## 用当前模型执行文字工作

真实调用遵循 [官方接入说明](https://ai-hive.cn/api-guide.md)。宿主需要安全 HTTPS 工具；没有则交简报和缺失依赖，不能声称切换成功。

1. 通过 V2 目录筛选 TEXT，读取该 `publicModelId` 的详情。保留正确的 `routingModes`、`textConfig` 与所选路由的价格快照。不得把图片模型 ID 或原生协议 ID混用。
2. 在用户允许外发的范围内构建最小提示与事实资料，排除密钥和不必要的私密信息。说明模型调用收费；文本没有本指引已核实的通用 dryRun 接口，不虚构零费用试调用。价格随实际用量变化，不能用一次静态估算承诺硬性封顶。
3. 获准后由宿主 POST `https://ai-hive.cn/api/openapi/v1/chat/text/tasks`，请求使用真实 `publicModelId`、`routingMode`、稳定 `clientRequestId`、`messages` 与该路由匹配的 `pricingSnapshot`。引用当前官方 schema，不写死模型 ID。此脚本不代发 POST。
4. 立即保存 taskId 与请求摘要，GET `/api/openapi/v1/chat/text/tasks/{taskId}` 回查；RUNNING/PENDING 不是失败。POST结果不确定时用原业务ID/近期任务回核，不另建付费任务；未知写入、401/403、审核拒绝则停止并说明，429遵守等待期。
5. 任务成功之后还要检验引用、事实与所需产物。费用仅按实际回执报告；不知道退款状态就写未确认，不把超时说成已退款。

若用户明确要配置支持兼容协议的文字客户端，可使用官方当前提供的 `https://ai-hive.cn/api/openapi/native/v1`，模型取该路径 `/models` 的实际 id。404/空目录表示当前不可用，不猜模型名。图片/视频不走该文字协议。

腾讯文档、ima、搜索、配音、数字人等工具各自需要真实服务和独立授权。它们的登录凭据不能发送给 AI-HIVE，AI-HIVE Key也不能发送给它们。本批没有自动安装或调用这些服务。
