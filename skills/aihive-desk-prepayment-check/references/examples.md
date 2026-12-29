# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：查供应商这半年预付款还有多少没冲掉。

实际执行：按确认关联汇入冲销和退款，分供应商订单计算余额。

验收：余额可展开到原付款，未关联冲销单独列示。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：同一张结算单好像把预付款冲了两次。

实际执行：检查冲销引用重复及累计超额，保留每次记录来源。

验收：输出候选差异，不直接删除记录或作账务调整。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、supplier_id、prepayment_id、currency、open_amount、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
