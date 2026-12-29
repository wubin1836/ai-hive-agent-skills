# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做网站不被收录，按我提供的材料输出能直接使用的结果。

实际执行：检查实际可访问页的状态码、robots和canonical，区分技术问题与不可保证的搜索收录结果。 限定页面集合并读取标签，合法访问可达链接记录真实状态；无法访问项单列，不擅自改站。

验收：问题有URL与证据，静态/在线检查分开，优先级可执行。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.html" --output "output/check-1.json"
```

## 场景2

用户请求：我只有导出的HTML，先查可能影响SEO的结构问题。

实际执行：检查标题、canonical、meta robots和本地链接映射，明确未进行线上HTTP/收录核验。

验收：交付文件级证据与未检查项，不生成虚构的收录或排名数据。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.html" --output "output/check-2.json"
```

