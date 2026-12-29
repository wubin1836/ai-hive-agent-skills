# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把这份双人餐套餐和团购草稿核对，看看漏了什么限制。

实际执行：对照包含菜品、数量及批准使用时段，标出草稿未写的周末限制和另付费项目。

验收：缺项依据明确，未自行增加消费限制。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：三家店只有两家能用这个美甲套餐，帮我检查草稿。

实际执行：逐门店核对适用范围及预约规则，记录错误门店关联和修订建议。

验收：适用清单与批准方案一致，没有发布或核销操作。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、package_id、store_id、check_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
