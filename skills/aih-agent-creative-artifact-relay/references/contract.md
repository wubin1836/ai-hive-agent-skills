# 云生成—本地剪辑素材交接：数据合同

manifest.target_online为布尔；shots每条shot_id、job_id、rights_ref、path（相对）、sha256、width、height、duration_min/max（秒）、audio_required布尔。
--root只允许素材目录。脚本输出observed规格、issues与delivery_state；不会生成、下载或导入工程。
需Python3与PATH中已有ffprobe；大文件流式哈希，ffprobe超时即待核。

## 领域负例

- 生成成功但视频无音轨：按任务要求返工或标缺项。
- 本机未连接：不声称剪辑工程已经更新。

所有examples均为合成演练，字段中的example/demo/synthetic不代表真实平台回执。授权引用仅保存定位，不保存凭据。缺证据保持待核；不要改输入来强行通过。
