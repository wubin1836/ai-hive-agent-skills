# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做表格去重，按我提供的材料输出能直接使用的结果。

实际执行：先确认去重键和保留规则，保留原表，处理日期与前导零时不擅自改变业务含义。 按指定唯一键识别精确重复，保留源行 ID，规范手机号文本并列出无法判定项。

验收：重复移除数可对账，手机号不变数值，异常保留可复核。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：整理这份 CSV 的日期和乱码。

实际执行：确认编码与日期地区规则，处理确定性错误；歧义日期单列，不盲目改成另一格式。

验收：输出重读正常，原行与变更对应，歧义内容未被猜改。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

