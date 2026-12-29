# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做图标转矢量，按我提供的材料输出能直接使用的结果。

实际执行：将授权标志重建为实际路径或形状，检查缩放与编辑能力，不把PNG嵌入SVG冒称矢量化。 按授权原图重建路径，保留字标和轮廓，检查viewBox、外链和字体，导出SVG及透明PNG并对照原图。

验收：SVG包含真实可编辑路径，视觉保持原标志，未确定细节已标注；不以嵌入位图冒充矢量。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.png" --output "output/check-1.json"
```

## 场景2

用户请求：把我画的标志草稿精修成矢量，不改变创意。

实际执行：按草稿重建路径，修正曲线、对齐和间距，保留创意结构并导出。

验收：视觉忠于草稿，节点和边界干净，源文件可放大编辑。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.png" --output "output/check-2.json"
```

