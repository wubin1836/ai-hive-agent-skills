# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把A客户要的两款设备报价、参数表和案例整理成一个包，先别发。

实际执行：对照两款型号核对报价版本，筛选获准案例，列出缺失质保说明，生成本地包与目录。

验收：两款资料分组明确；缺件不伪造；没有向客户发送。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这个客户只需要基础版，去掉内部备注和其他方案。

实际执行：基于允许对外的副本筛选基础版资料，保留来源与删除项记录并复核敏感内容。

验收：交付包只含基础版批准材料，原文件未覆盖。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、client_id、package_id、approved_version。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
