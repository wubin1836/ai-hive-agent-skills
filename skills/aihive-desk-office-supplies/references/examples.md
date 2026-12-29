# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：按安全库存列本周要补的打印纸和墨盒。

实际执行：核对现存与确认在途，按规格和包装单位计算缺口。

验收：清单含建议数量与依据，没有把在途重复采购。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：纸巾有按箱和按包记录，先帮我查库存。

实际执行：使用明确换算关系；缺箱规时单列不能合计项。

验收：不猜每箱包数，计算口径可回查。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、item_id、unit、available_qty、suggested_qty、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
