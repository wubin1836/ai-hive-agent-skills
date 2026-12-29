# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做Word变PPT，按我提供的材料输出能直接使用的结果。

实际执行：按读者目标将长文改为页面论点，保留出处和图表，交付可编辑演示文件而非文件改后缀。 提取章节和关键表格，保留页段引用，压缩叙述后实际生成 10 页 PPTX。

验收：每页主要结论能回查来源，有可编辑正文及删减清单。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：这份扫描 PDF 能转成课件吗？

实际执行：先检查 OCR 环境和清晰度，识别后标疑点，再重建文本幻灯片；缺 OCR 明确未完成。

验收：不把扫描截图冒充可编辑文本，识别不确定内容可定位复核。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

