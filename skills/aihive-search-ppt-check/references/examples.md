# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做PPT错别字检查，按我提供的材料输出能直接使用的结果。

实际执行：将事实核验与版式错误分开，列页码和位置；不能仅XML无错就判断视觉通过。 只读提取对象并渲染全部页面，定位缺字、越界、遮挡和过小字号。

验收：按页报告问题截图和优先级，原文件没有改动。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：核对这份 PPT 是否用了指定品牌字体和颜色。

实际执行：读取主题及对象直接格式，按用户规则列出违规对象，再看实际显示是否替代字体。

验收：问题精确到页和对象，没安装的字体与未覆盖检查明确。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

