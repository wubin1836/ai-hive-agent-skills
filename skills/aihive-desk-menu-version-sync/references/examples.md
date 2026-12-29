# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：新菜单批准了，找出外卖和店内菜单哪些还没更新。

实际执行：按菜品与份量匹配两个渠道，列出真实差异与允许的渠道价差，生成更新草稿。

验收：差异逐项有来源，没有把合法渠道价差误判成错误。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：只把这三款饮品的大杯名称改对，价格不动。

实际执行：锁定三款大杯字段，预览名称变更，复核小杯和价格字段保持原样。

验收：修改范围准确，未获授权时仅交付草稿。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、dish_id、target_channel、update_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
