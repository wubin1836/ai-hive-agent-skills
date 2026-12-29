# 离线评分器

在本技能目录运行：

```sh
python3 -B scripts/score.py examples/rubric-blocked.synthetic.json
python3 -B -m unittest discover -s tests -v
```

退出码0：pass；1：blocked、incomplete或fail；2：输入非法。示例会返回1，因为关键权限失败。

threshold 为0–1有限数；criteria 不能为空，id唯一，critical/observed为布尔，weight为正有限数，score为0–1或null。未观测、缺证据引用或null分数均算未测，整体分数为null。任一已观测关键项非满分直接阻断。平均分只能聚合有效输入，不能证明评价人诚实或样本有代表性。
