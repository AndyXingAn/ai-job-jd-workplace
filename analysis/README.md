# AI 岗位术语词频分析

本目录包含对仓库中 10128 条 AI 相关技术岗位 JD 的术语词频统计结果和复现脚本。

## 文件说明

| 文件 | 说明 |
|---|---|
| `ai_terms_freq.csv` | 按 DF（文档频率）降序排列的术语频率表，含 term / category / tf / df / df_pct |
| `ai_terms_stats.json` | 完整统计结果，包括语料信息、各分类术语、发现的高频词和过于宽泛的词（如「模型」「算法」） |
| `analyze_ai_terms.py` | 分析脚本 |

## 如何复现

脚本中硬编码了路径，复现前请修改脚本顶部常量：

```python
ROOT = Path("../companies")        # 指向仓库根目录下的 companies/
OUT = Path(".")                    # 输出到当前 analysis/ 目录
```

然后执行：

```bash
cd analysis
python3 analyze_ai_terms.py
```

输出：
- `ai_terms_freq.csv`
- `ai_terms_stats.json`

## 方法简述

- **语料范围**：仅提取 `岗位名称`、`岗位职责`、`任职要求`、`加分项` 等核心字段，排除 URL、采集日期、「未提供」等元数据
- **术语归并**：中英文/缩写别名合并为同一规范术语（如 `大模型`/`Large Language Model`/`LLM` → `大模型/LLM`）
- **TF（词频）**：同一 JD 内该术语所有别名的非重叠匹配总数
- **DF（文档频率）**：至少命中一次该术语的 JD 数量
- **英文词边界**：字母/数字边界敏感，大小写不敏感
- **宽泛词提示**：`AI`、`人工智能`、`算法`、`模型` 等过于宽泛，仅作备注，不纳入脑图主干
