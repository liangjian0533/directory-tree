# directory-tree

目录树生成工具。以树形结构输出文件夹层级，支持深度限制、名称过滤与结果导出。仅依赖 Python 标准库。

## 用法

```bash
# 基本用法
python tree.py ./project

# 限制深度并排除 node_modules 与 .git
python tree.py ./project --depth 2 --exclude node_modules .git

# 输出到文件
python tree.py ./project --output tree.txt
```
