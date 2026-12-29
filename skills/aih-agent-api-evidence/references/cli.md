# 离线判定器

在本技能目录运行：

```sh
python3 -B scripts/evaluate.py examples/evidence-blocked.synthetic.json
python3 -B scripts/evaluate.py examples/evidence-complete.synthetic.json
python3 -B -m unittest discover -s tests -v
```

退出码0：所给四项证据字段完整；1：blocked或incomplete；2：输入非法。所有包内回执都是合成数据；只有真实任务生成的脱敏证据可以支持实际接入结论。不要保存秘密或原始私人提示。

JSON 顶层只有 capabilities；键为 models、inference、stream、tools，可缺项。记录 observed 必须是真布尔，result 为 pass/fail/unknown，evidence_ref 为非空字符串，http_status 为100–599整数。details 只保存最少判断字段，完整形状见合成示例。脚本不读取 evidence_ref、不访问供应商。它不能证明用户填的字段真实。
