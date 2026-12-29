# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把这单退货的照片、物流和聊天整理成举证材料。

实际执行：按订单核对各文件，建立时间线并列出缺少开箱连续记录的环节，整理副本。

验收：证据索引完整，不把孤立照片当成完整开箱证明。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：平台要补充签收和损坏时间，先帮我核对。

实际执行：比较物流签收时间与照片元数据及聊天描述，冲突处原样标注并给出待补列表。

验收：冲突没有被静默修正，未自动提交平台。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、after_sales_id、evidence_id、event_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
