# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做图片背景透明，按我提供的材料输出能直接使用的结果。

实际执行：保留发丝、透明物体与投影需求，输出真正含alpha的PNG并在不同底色上检查边缘。 分割杯体并修正杯把孔洞，导出Alpha图，在深浅底检查杯缘和孔洞。

验收：实际Alpha通道有效，杯把内孔透明，杯体完整且没有白底残留。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.png" --output "output/check-1.json"
```

## 场景2

用户请求：给这张人像去背景，头发边缘别一刀切。

实际执行：采用可用的人像分割与细边蒙版，保留半透明发丝并做两种底色预览。

验收：发丝过渡合理；不能自动修好的边缘单列，不把粗糙掩膜说成完成精修。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.png" --output "output/check-2.json"
```

