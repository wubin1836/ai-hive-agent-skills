# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：开播前检查这二十个挂车链接有没有挂错款。

实际执行：逐条打开最终商品，对照排品SKU和店铺，记录错款及无法访问链接。

验收：每条有检查时点和商品ID，不可访问项未伪称正常。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：编号七的价格和排品表不一致，帮我核实。

实际执行：检查页面价格条件与批准排品价，区分会员优惠和普通售价，保留截图来源。

验收：差异解释有证据，没有下单或改价。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、live_session_id、product_id、link_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
