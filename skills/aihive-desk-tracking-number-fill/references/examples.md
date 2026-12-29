# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把仓库运单表匹配到订单表，先给我看回填结果。

实际执行：按订单号关联，保留两包裹记录，列出三个仅姓名可匹配的待确认项。

验收：不确定项未写入，预览显示原值和拟填值。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：昨天回填超时了，别重复操作，查一下哪些成功。

实际执行：根据原任务批次回读平台已有运单和日志，确认成功、失败和仍未知状态。

验收：只重试用户确认的失败项，未知项不当作失败重新提交。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、order_id、tracking_number、match_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
