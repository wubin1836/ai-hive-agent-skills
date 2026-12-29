# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：核对今天的发布计划哪些有真实链接，整理回执。

实际执行：逐项验证提供链接的账号和状态，把缺链接、审核中及已发布分别登记。

验收：台账每个成功项有真实内容ID，未帮用户补发。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：同一个链接被同事填了两遍，查下是不是重复发布。

实际执行：比较最终内容ID与账号，区分重复登记和真实两个不同帖子。

验收：不把两条表格记录当两次发布，不删除任何帖子。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、plan_item_id、published_content_id、publication_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
