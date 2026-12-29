# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：这两款产品参数改了，整理给三个经销商的更新包，先别发送。

实际执行：按渠道范围筛选批准资料，生成新版副本和旧新差异，核对没有混入其他产品。

验收：三个包及对应替换清单齐全，无外部发送。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：上次只发送成功两家，查清楚第三家的状态再处理。

实际执行：依据原任务的收件目标和真实回执核对第三家，未知状态先查询而非直接补发。

验收：已成功对象不重复发送，缺回执时不声称已送达。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、dealer_id、package_version、delivery_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
