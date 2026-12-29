# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做图片批量改大小，按我提供的材料输出能直接使用的结果。

实际执行：明确像素、文件体积与比例，避免把缩放当裁切；按原文件建立一一对应输出表。 用代表图试转后批量缩放、白底合成和JPG编码，逐个重新探测尺寸与大小。

验收：每个成功文件是真JPG、长边不超1600且小于300KB；无法兼顾的图片单独列出。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.png" --output "output/check-1.json"
```

## 场景2

用户请求：这些WebP转成PNG，文件名保留，删除定位信息。

实际执行：核验解码支持，真实转换到新目录，仅按要求清理定位元数据并保留Alpha。

验收：PNG均能打开，命名可回溯原图，定位字段已检查移除。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.png" --output "output/check-2.json"
```

