# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做图片提取文字，按我提供的材料输出能直接使用的结果。

实际执行：先识别扫描还是文本层，OCR需实际引擎；保留页码、表格结构与低置信度词的人工校对项。 检测 OCR 和语言包，识别各页并叠加真实文本层，重新提取与搜索关键字。

验收：PDF 可搜索，原页外观保留，数字疑点和未处理页明确。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把这几张会议白板照片转成文字。

实际执行：在可用 OCR 中处理图像，保留照片编号与区域顺序，手写不确定处标注。

验收：输出可编辑文本及来源，不能识别的字不补造成确定内容。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

