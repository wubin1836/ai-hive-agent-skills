# 时间线核对脚本

只接受下述字段及 clip 的可选 speed: 1；多余字段会被拒绝。sources 和 clips 各最多 10000 项。

运行：`python3 -B scripts/timeline_audit.py /absolute/input.json`。读取 JSON、输出核对结果，不修改媒体或访问网络。成功退出 0，输入错误退出 2。

```json
{"mode":"gapless_speed1","sources":[{"id":"S1","duration":20}],"clips":[{"id":"C1","source":"S1","in":1,"out":4,"start":0},{"id":"C2","source":"S1","in":10,"out":12,"start":3}]}
```

所有时间是十进制秒，不接受 SMPTE 时码；最多六位小数，范围 0–10000000。sources 中的时长须由真实媒体探测得到，并在外部证据记录文件路径/哈希。脚本不读媒体，无法替你证明这一步。

source id 和 clip id 分别唯一；剪辑必须按时间线顺序给出，第一段从 0 开始，下一段 start 等于上一段 end。in/out 为源素材边界，out 不含该边界之后内容；0 ≤ in < out ≤ 源时长。本版本只支持无缝直切、原速 1，明确不支持空隙、重叠转场、多轨、变速、帧取整或音视频同步验收；遇这些需求应使用实际剪辑工具对应检查，不能删掉转场伪装通过。

例中每段长度分别为 3、2 秒，总计 5 秒。任何缺失素材引用、越界、间隙、重叠都应失败。数值通过后，仍须渲染、解码、检查画面连续性/声音/帧率与最终播放时长。计算一致不等于影片完成。

测试：在 Skill 目录执行 `python3 -B -m unittest discover -s tests -v`。
