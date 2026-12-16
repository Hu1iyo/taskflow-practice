import pytest
from taskflow.models import Task
from taskflow.events import EventBus
from taskflow.manager import TaskManager
from taskflow.analytics import AnalyticsService
from taskflow.storage import JsonStorage
from taskflow.exceptions import ValidationError, TaskNotFoundError, StorageError


class FakeStorage:
    def __init__(self) -> None:
        self.tasks: list[Task] = []

    def load_all(self) -> list[Task]:
        return list(self.tasks)

    def save_all(self, tasks: list[Task]) -> bool:
        self.tasks = list(tasks)
        return True


def test_add_and_complete_task():
    mgr = TaskManager(FakeStorage(), EventBus())
    t = mgr.add_task("Сдать практику", 3)
    assert t.id == 1
    assert not t.is_done

    done_t = mgr.complete_task(1)
    assert done_t.is_done


@pytest.mark.parametrize("bad_title,bad_prio", [("", 2), ("  ", 2), ("ab", 2), ("Норма", 0), ("Норма", 5)])
def test_validation_errors(bad_title, bad_prio):
    mgr = TaskManager(FakeStorage(), EventBus())
    with pytest.raises(ValidationError):
        mgr.add_task(bad_title, bad_prio)


def test_not_found_errors():
    mgr = TaskManager(FakeStorage(), EventBus())
    with pytest.raises(TaskNotFoundError):
        mgr.complete_task(99)
    with pytest.raises(TaskNotFoundError):
        mgr.delete_task(99)


def test_analytics_summary():
    svc = AnalyticsService()
    assert svc.summary([])["rate"] == 0.0

    tasks = [Task(1, "A", 1, True), Task(2, "B", 1, False)]
    res = svc.summary(tasks)
    assert res == {"total": 2, "done": 1, "rate": 50.0, "priorities": {1: 2}}


def test_json_storage_integration(tmp_path):
    file_path = tmp_path / "tasks.json"
    storage = JsonStorage(str(file_path))
    mgr = TaskManager(storage, EventBus())
    mgr.add_task("Проверка файла", 1)

    mgr2 = TaskManager(storage, EventBus())
    assert len(mgr2.get_all()) == 1
    assert mgr2.get_all()[0].title == "Проверка файла"

    file_path.write_text("{broken json", encoding="utf-8")
    with pytest.raises(StorageError):
        storage.load_all()
