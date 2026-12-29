# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做旧PPT换模板，按我提供的材料输出能直接使用的结果。

实际执行：保留原图表和页序，映射目标母版及字体，检查内容溢出，不将截图铺到模板上冒充可编辑。 建立源页到模板版式映射，在模板副本内迁移对象并检查旧字体、页脚残留。

验收：新版 PPTX 可打开，数据未丢，全部页面遵循模板或标为例外。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把 4:3 课件换成这份 16:9 模板。

实际执行：按目标比例重新布局而非横向拉伸，调整图片裁切和文本框宽度。

验收：对象不变形，内容完整，逐页预览通过且说明无法迁移对象。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

