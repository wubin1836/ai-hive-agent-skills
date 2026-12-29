# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把这批鞋图改成货号加颜色加角度，并给上传顺序。

实际执行：对照拍摄单与SKU表确认正面侧面细节，生成命名预览，另存副本并输出顺序表。

验收：所有已确认图片可回溯原名，无法识别的图单列。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：平台不接受中文文件名，帮我整理这六十张商品图。

实际执行：使用已确认ASCII货号命名，检测字符和同名冲突，核对文件内容未改变。

验收：六十张均有结果或异常记录，没有覆盖冲突文件。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、original_name、proposed_name。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
