# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做两份Word找不同，按我提供的材料输出能直接使用的结果。

实际执行：按段落与表格列位置差异，保留原件；合同差异只做文本对比，不自动作法律结论。 对齐章节和表格后比较内容，输出旧值、新值及双方定位，不改原件。

验收：可逐条复核差异，无法匹配的移动段落单列。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：给我能接受或拒绝修改的红线 Word。

实际执行：先检查宿主原生修订能力，实际比较生成并验证修订节点；能力不足时明确不能完成该格式。

验收：交付的红线 DOCX 真正支持接受/拒绝，不以红字报告替代。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

