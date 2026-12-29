# 有限静态规则

当前检查：非空html lang、非空title、重复ID、label for目标存在、输入控件的显式/包裹标签或简单ARIA名称、img的alt属性、ARIA labelledby/describedby引用、空链接/按钮文本、图像输入按钮alt。

- hidden或aria-hidden=true子树不参与普通可见控件检查；这不是完整浏览器可见性推断。
- script/style/template文本不当作按钮名称。
- 空alt输出review，需人工判断是否为装饰图。
- 简单名称推断不是完整Accessible Name算法；复杂ARIA、CSS生成内容、Shadow DOM和JS改动需浏览器验证。
- 源行号来自HTML解析器；不运行脚本、不访问任何外链。
- 输出目录必须不存在；检查不会修改源HTML。

assets/example.html为虚构缺陷样例，故意有未标注输入框和缺alt图片。
