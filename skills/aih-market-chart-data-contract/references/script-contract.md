# 比率核对脚本

输入只接受下述字段；额外百分比、权重或未声明字段会被拒绝，避免静默忽略业务条件。

运行：`python3 -B scripts/rate_audit.py /absolute/input.json`。仅读取文件并输出 JSON；成功退出 0，输入错误退出 2。不写入原始数据，不访问网络。

输入示例：

```json
{"metric":"转化率","cohort":"自然流量","unit":"会话","period":"2026-10-01","segments_disjoint":true,"rows":[{"id":"A","numerator":1,"denominator":10},{"id":"B","numerator":90,"denominator":100}]}
```

四个口径字段必须为非空字符串。rows 为 1–10000 个互斥分组，id 不重复；若行中另有口径字段，须与顶层完全一致。分子、分母为 0 到 10^18 的整数计数，可用十进制字符串；分子不能大于分母。本工具不适用毛利率、负值回报或重复归因指标。

结果：各行及总分子/总分母；百分数四位小数。例中合并为 91/110 = 82.7273%，不是 50%。分母为零时 percent 为 null、status 为 undefined。未知计数不能写成零。

segments_disjoint 是输入方的明确声明，不是脚本推断。必须先人工核对源表去重、时间窗、单位和分组互斥性。工具不能证明样本真实、独立性、显著性、因果或图表正确；实际图形仍须另行生成与回读。

运行测试：在 Skill 目录执行 `python3 -B -m unittest discover -s tests -v`。
