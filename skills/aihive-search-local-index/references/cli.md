# CLI、格式与索引生命周期

环境：Python 3.9及以上；SQLite需要FTS5和trigram tokenizer（仅依赖运行时已有SQLite，不联网安装扩展）。缺少时build报错且不输出正式数据库。先运行 `python3 scripts/document_index.py --help` 查看命令。

## 建立与更新

```bash
python3 scripts/document_index.py build --root /absolute/path/source-docs --database /absolute/path/index-store/docs.sqlite
python3 scripts/document_index.py update --root /absolute/path/source-docs --database /absolute/path/index-store/docs.sqlite
python3 scripts/document_index.py stats --database /absolute/path/index-store/docs.sqlite
```

`build`只建立尚不存在的数据库，以临时文件加不覆盖的提升方式交付。重复建立会拒绝。`update`必须再次显式指定相同资料根目录；对自己的索引执行事务更新，失败会回滚，不读取或修改其他目录的源文件。

每次更新读取受支持文件的字节以计算SHA256；哈希与解析器版本不变时不再解析正文。新增/变更文件重建其正文单元；源文件已删除、变成隐藏项或被排除时去掉旧索引记录。不可读或不能解析文件进入失败状态，旧命中不保留为已读内容；未能完整遍历目录时停止整个更新。

默认单文件5 MiB、5000个普通文件；可显式用 `--max-bytes`、`--max-files`调整，允许范围分别为1字节至20 MiB、1至50000文件。受支持且未因单文件上限跳过的文件总量不得超过128 MiB。超限应按子目录建立多个库。

输出JSON包含 `changed_or_rechecked_files`、`unchanged_parsed_files`、`deleted_from_index`、逐文件状态、排除项和统计。`deleted_from_index`只表示索引记录删除，不是源文件删除。

## 查询

```bash
python3 scripts/document_index.py query --database /absolute/path/index-store/docs.sqlite --text '交付周期六周' --limit 20
python3 scripts/document_index.py query --database /absolute/path/index-store/docs.sqlite --text '金额'
```

查询字符串按字面值处理，不作为SQL或FTS操作表达式。三字及以上先通过FTS5 trigram选择候选，再用大小写敏感子串验证；不足三字直接做子串扫描。最多返回100个命中片段；达到limit不代表所有命中都已展示。

每个结果包含：

- `path`：相对授权根目录的路径。
- `locator_kind`、`locator`：文本原行号，或HTML文本块起始位置对应的源文件行号。
- `text_offset`：该文本单元中的字符偏移；不是原文件字节偏移。
- `snippet`：有限上下文，不是完整原文。
- `source_sha256_at_index`：索引时的原文件字节哈希。

查询不回读源文件，结果可能过期；需要检查当前版本时先明确update。TXT/Markdown按非空行分单元，HTML按文本块分单元，跨行或跨块短语不保证命中。

## 格式边界

UTF-8 BOM可接受；其他编码、NUL字节明确失败。HTML剔除script/style/template/noscript内容并解析实体，不运行CSS/JavaScript，不保证视觉隐藏元素被识别。PDF、Office、EPUB、扫描件、图片等列为不支持：没有任何OCR、自动转换、云端Embedding或全格式检索承诺。

数据库保留可读资料正文，不是加密保险箱。退出码0表示本次命令完成，仍需看逐文件失败/跳过状态；退出码2表示命令停止。
