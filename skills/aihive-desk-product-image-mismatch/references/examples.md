# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：看看这批商品有没有把蓝色SKU挂成黑色图。

实际执行：逐SKU实际查看当前图和批准参考，区分明显错色与光照无法判断，输出对应证据。

验收：疑似项单列，不凭文件名声称已完成看图。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这款换了包装，找出还用旧包装图的位置。

实际执行：以新旧批准参考对比主图、规格图与详情，记录每处旧图来源及替换候选。

验收：旧图位置可定位，替换清单没有混入未批准新图。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、asset_ref、check_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
