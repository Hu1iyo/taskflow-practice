# Спецификация моделей и контрактов (День 2)

## 1. Модель данных `Task`
* `id: int` — уникальный идентификатор задачи.
* `title: str` — название задачи.
* `priority: int (1..4)` — уровень приоритета (`LOW=1`, `MEDIUM=2`, `HIGH=3`, `CRITICAL=4`).
* `status: TaskStatus` — текущий статус (`NEW`, `IN_PROGRESS`, `DONE`).
* `is_done: bool` — флаг выполнения (по умолчанию `False`).
* `tags: list[str]` — список строковых тегов (по умолчанию пустой список).

## 2. Контракт хранилища `IStorage`
* `save_all(tasks: list[Task]) -> bool` — сохраняет переданный список задач.
* `load_all() -> list[Task]` — возвращает все сохранённые задачи.
* `find_by_id(task_id: int) -> Task | None` — ищет задачу по ID.

## 3. Контракт менеджера `ITaskManager`
* `create_task(title: str, priority: int, tags: list[str]) -> Task` — создаёт новую задачу.
* `get_all_tasks() -> list[Task]` — возвращает список всех задач.
* `complete_task(task_id: int) -> bool` — отмечает задачу выполненной.
* `delete_task(task_id: int) -> bool` — удаляет задачу по ID.
* `filter_by_tag(tag: str) -> list[Task]` — возвращает задачи, содержащие указанный тег.

## 4. Модуль валидации (`Validator`)
* `validate_task_data(title: str, priority: int, tags: list[str]) -> (bool, str)`
  * Проверяет, что заголовок после очистки пробелов содержит минимум 3 символа.
  * Проверяет, что приоритет входит в диапазон `1..4`.
  * Проверяет формат тегов (непустые строки без недопустимых символов).
  * Возвращает флаг успеха (`bool`) и текстовое описание результата без вывода в консоль.

## 5. Расширение `TaskManager` (День 3 + ДЗ)
* `add_task(title: str, priority: int, tags: list[str]) -> Task` — валидирует данные через `Validator`, присваивает автоинкрементный ID и сохраняет задачу в приватную коллекцию в памяти.
* `get_by_priority(priority: int) -> list[Task]` — возвращает задачи с указанным уровнем приоритета.
* `search_by_title(query: str) -> list[Task]` — поиск задач по подстроке в заголовке без учета регистра символов (ДЗ).
* `get_statistics() -> dict / struct` — возвращает сводку по задачам: всего задач, выполнено, осталось (ДЗ).
