# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做截图表格转Excel，按我提供的材料输出能直接使用的结果。

实际执行：重建行列与合并单元格，核对数字和合计，低置信度单元格标注而非自动补数字。 提取指定表格，保留货号为文本并核对价格单位，写成真实 XLSX 再回读。

验收：行列可编辑，货号不丢零，价格疑点有原页位置。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把这两张扫描表接成一个表格。

实际执行：先检查 OCR，提取后识别续表与重复表头，校验行数及合计，不猜模糊数字。

验收：跨页合表关系清楚，低置信单元格单列，交实际表格文件。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

