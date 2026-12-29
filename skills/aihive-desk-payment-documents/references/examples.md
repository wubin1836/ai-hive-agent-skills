# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：明天付款的12笔申请，先查附件缺什么。

实际执行：按公司清单逐单匹配附件，列缺件及主体金额冲突。

验收：12笔都有状态，齐备不被写成已批准付款。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这次供应商换了收款账号，把风险点列出来。

实际执行：比较已提供主数据与申请，突出账号变化和缺少的确认材料。

验收：交付人工核验项，不认定新账号真实或发起转账。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、payment_request_id、required_item、material_state、attachment_ref、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
