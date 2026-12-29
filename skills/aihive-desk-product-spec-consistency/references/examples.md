# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：检查商品详情里的容量和包装数量有没有写错。

实际执行：对照批准主表读取详情文字与图中参数，将单件容量和整箱数量分开比对。

验收：问题定位到页面或图号，不混淆单件与整箱口径。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：旧包装和新页面尺寸不一样，帮我找冲突来源。

实际执行：先核对版本与测量口径，分别保留外包装和商品尺寸，再标记真正不一致处。

验收：报告解释冲突条件，不直接把所有尺寸改成同一个数。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、field_name、check_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
