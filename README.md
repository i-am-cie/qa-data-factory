# qa-data-factory

确定性测试数据工厂，面向软件测试场景。纯 Python 标准库实现，离线运行、无需大模型或第三方服务；所有随机生成都可固定种子复现，配套完整 pytest 单元测试与 GitHub Actions CI。

## ✨ 功能

| 模块 | 能力 |
| --- | --- |
| `validators` | 中国大陆手机号、邮箱、18 位身份证（含校验位）、真实日历日期格式校验 |
| `generators` | 可复现地生成中文姓名、手机号、邮箱、日期与组合记录 |
| `boundaries` | 数值/长度边界值用例、等价类划分、空值识别 |
| `masking` | 手机号、邮箱、身份证号的隐私脱敏 |

## 📁 目录结构

```
src/qa_data_factory/
├── validators.py    # 格式校验
├── generators.py    # 随机数据生成（种子可复现）
├── boundaries.py    # 边界值与等价类
└── masking.py       # 脱敏
tests/
├── test_validators.py
├── test_generators.py
├── test_boundaries.py
└── test_masking.py
```

## 🚀 快速使用

```python
from qa_data_factory import generators, validators, masking

record = generators.generate_record()
# {'name': '王磊', 'phone': '138...', 'email': '...@example.com', 'date': '...'}

validators.is_valid_phone(record["phone"])   # True
masking.mask_phone(record["phone"])          # '138****5678'
```

固定种子以便复现：

```python
import random
rng = random.Random(42)
record = generators.generate_record(rng=rng)
```

边界值用例：

```python
from qa_data_factory import boundaries

boundaries.numeric_boundary_cases(1, 10)
# [{'value': 0, 'kind': 'invalid_below_min'},
#  {'value': 1,  'kind': 'valid_min'},
#  {'value': 10, 'kind': 'valid_max'},
#  {'value': 11, 'kind': 'invalid_above_max'}]
```

## ✅ 运行测试

```bash
pip install -r requirements-dev.txt
pytest tests/ -q
```

测试不依赖任何外部服务；身份证校验位等规则在本地计算并断言。

## 🔗 与 AI 测试工具链的关系

本仓库是确定性的测试数据与用例设计辅助，与基于 Ollama 的 AI 测试工具链互补：AI 工具负责从需求生成用例与脚本，本仓库负责提供合规、可复现、可脱敏的测试数据和边界分析。

## 📝 License

MIT
