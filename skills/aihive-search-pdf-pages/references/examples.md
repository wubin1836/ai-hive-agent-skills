# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做PDF删页抽页，按我提供的材料输出能直接使用的结果。

实际执行：按显式页码映射生成副本，检查页面数量、书签与旋转；不直接覆盖原PDF。 解析每份页数，建立 A 全部、B 第 1–2 页、C 全部的序列，生成新 PDF 并核对。

验收：输出顺序和页数正确，有来源页映射，原件不变。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把第 4 页转正，再拆出第 2 到 6 页。

实际执行：确认物理页号和旋转角度，在新 PDF 中旋转并提取指定区间。

验收：共 5 页且原第 4 页方向正确，渲染抽检没有裁切。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

