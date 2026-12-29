# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：收银扫码老是出错，核对这些条码和商品表。

实际执行：实际解码提供标签，比较主表SKU，列出一码映射两款和前导零丢失项。

验收：问题有解码值证据，不把校验位通过当官方认证。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：新到商品条码有重复，先给我异常清单。

实际执行：区分单品码与箱码，结合批准包装关系确认允许复用和冲突。

验收：异常按真实包装层级判断，未直接改商品码。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、barcode_text、check_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
