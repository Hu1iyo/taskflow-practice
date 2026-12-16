# taskflow-practice
# TaskFlow CLI

Учебный кросс-языковой проект (Python 3.10+ / C++17) — модульный консольный трекер задач.

## Структура
* `docs/` — архитектурная схема и спецификации контрактов.
* `python_app/` — реализация на Python.
* `cpp_app/` — реализация на C++.
* `tests/` — модульные тесты.

## Сборка, запуск и проверка качества (День 9)

### Python (`pyproject.toml`)
```bash
cd python_app
pip install -e .
ruff check . && mypy --strict taskflow
pytest -v
python main.py
```

### C++ (`CMakeLists.txt`)
```bash
cd cpp_app
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
./build/test_runner
./build/taskflow_cli
```

### Непрерывная интеграция (CI)
В репозитории настроен пайплайн `.github/workflows/ci.yml`, который автоматически запускает статический анализ, компиляцию CMake с флагами `-Wall -Wextra -Wpedantic -Werror` и полный набор тестов при каждом `push` в GitHub.
