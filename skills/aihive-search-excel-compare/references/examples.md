# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做两张Excel找改动，按我提供的材料输出能直接使用的结果。

实际执行：对齐工作表和稳定键，区分新增、删除、值变、公式变，交付带定位的差异报告。 检查订单号唯一性后按键比较金额，分开新增、删除、修改和重复订单。

验收：每项带原值新值及双方位置，行排序变化不误报。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：这两版预算表哪些公式被改了？

实际执行：按表名和坐标比较公式文本，另列缓存值差异和新增公式，不把缓存当最新重算。

验收：公式改动可定位，是否重算明确，源表不变。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

