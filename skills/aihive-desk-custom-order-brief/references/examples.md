# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：客户要定制招牌，把聊天整理成制作前确认单。

实际执行：提取尺寸、安装位置和已确定文字，标记缺单位及材质未选项，生成带来源的草稿。

验收：未确认项突出显示，没有从效果图猜招牌实尺寸。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：客户刚改了颜色，帮我看和上一版还有哪些冲突。

实际执行：将最新明确改色消息与上版确认单对照，保留文字、尺寸等未要求修改的字段。

验收：变更范围清楚，未把整版重新标成客户已确认。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、custom_project_id、requirement_version、confirmation_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
