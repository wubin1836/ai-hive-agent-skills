# 离线讲义辅助器

环境：Python 3.9及以上，仅标准库；核心转换不依赖Office、外网或AI-HIVE账号。先用 `python3 scripts/pptx_handout.py --help` 确认当前命令。

## 参数

```bash
python3 scripts/pptx_handout.py /absolute/path/source.pptx --output /absolute/path/new-handout
python3 scripts/pptx_handout.py /absolute/path/source.pptx --output /absolute/path/new-teacher-handout --include-hidden
python3 scripts/pptx_handout.py /absolute/path/source.pptx --output /absolute/path/new-student-handout --no-notes
```

- 默认保留可见幻灯片，按源页号编排；隐藏页进入跳过记录，不重新编号掩盖来源。
- `--include-hidden` 纳入隐藏页并明确标注。
- `--no-notes` 不读取/导出备注文字，适合只要页面正文的材料；它不是全面隐私审查，页面正文仍须用户核对。
- `--output` 必须不存在；重复运行请选择新目录。退出码0表示结构提取与文件写出成功，2表示错误，不代表完成Office/浏览器视觉验收。

## 文件与定位

- `handout.md`：纯文本可编辑讲义。原生表格转为Markdown表格，新增“列1”等结构表头不是原表事实。
- `handout.html`：离线可打开的HTML讲义；文字与表格可在源码或HTML编辑工具继续修改，不声称浏览器有富文本编辑器。
- `source-map.json`：源文件SHA256、真实页序、隐藏策略、页/对象ID、正文与备注内容、备注关系及转换限制。
- `warnings.json`：跳过隐藏页、未包含图片/图表等对象、外部关系和通用限制。

源页对象顺序不一定等于视觉阅读顺序；跨栏、叠放文字或公式图像必须回看原页。支持UTF-8 OOXML成员；严格命名空间变体、加密、损坏或异常包可能停止，不绕过保护。

安全上限：源包128 MiB，展开总量128 MiB，单成员16 MiB，最多5000个成员；超过1 MiB的成员检查异常压缩比。脚本只在内存读取ZIP成员，不解包到任意路径，不跟随源文件符号链接。

运行中源文件改变会停止；输出仅创建新目录，不覆盖已有文件。源文件和来源映射都可能含敏感信息，结果默认仅交本地用户。
