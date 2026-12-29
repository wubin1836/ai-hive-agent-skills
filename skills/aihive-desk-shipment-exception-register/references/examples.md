# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：找出这批包裹中超过三天没更新的，整理跟进表。

实际执行：按授权轨迹与指定三天规则筛选，记录最后事件时间及查询时点，缺轨迹单列。

验收：无更新包裹只标停滞，不直接判为丢失。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：客户说没收到但显示签收，整理需要核实的信息。

实际执行：并列平台签收记录和客户陈述，列出需确认的签收凭证和地址信息。

验收：双方来源分开，没有擅自认定虚假反馈或启动退款。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、tracking_number、order_id、exception_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
