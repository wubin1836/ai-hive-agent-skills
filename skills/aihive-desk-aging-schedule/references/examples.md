# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：按月底做0到30、31到60、61到90和90天以上账龄表。

实际执行：确认起算日并对未结余额分桶，测试各边界日。

验收：区间无重复缺口，总额与未结明细一致。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：把已到期还没结清的列出来，别混入没到期的。

实际执行：使用明确到期日算逾期天数，缺到期日单列。

验收：未到期余额分开显示，缺日期不猜合同账期。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、document_id、as_of_date、open_amount、aging_bucket、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
