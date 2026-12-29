# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做Excel公式报错修复，按我提供的材料输出能直接使用的结果。

实际执行：定位公式引用和边界，修复后用实际计算引擎重算，未重算缓存不能当作验证完成。 只读公式依赖，定位断裂引用和相关汇总，列出修复建议与影响范围。

验收：问题精确到单元格，原件未改，静态判断与未重算范围明确。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：修复这列求和公式，并核对样例结果。

实际执行：按确认规则修改副本，在可用计算引擎重算，回读公式值与样例对照。

验收：实际结果符合样例，公式差异可查，缺引擎时不标成功。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

