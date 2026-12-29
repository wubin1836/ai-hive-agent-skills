# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：供应商说欠12万，我们账上10万，找差在哪。

实际执行：对齐账期与单据，分别展开期初、发生和付款未冲销差异。

验收：2万差额有明细组成，未匹配项明确未确定。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：把供应商对账单与采购应付表逐笔对上。

实际执行：使用供应商和单号精确匹配，重复单号与口径冲突单列。

验收：每行两方原值及来源齐全，不能匹配的不强行合并。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、supplier_id、document_id、currency、difference_amount、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
