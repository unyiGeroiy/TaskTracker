from datetime import date

import pytest

from task_tracker.models import Status, Task


def test_new_status():
    task1 = Task("Study prog")
    assert task1.status == Status.NEW
    assert task1.completed_at is None


def test_done_check_time():
    task2 = Task("Study a lot prog")
    task2.move_to(Status.DONE)
    assert task2.completed_at is not None and task2.status == Status.DONE


def test_done_remove_to_progress_time():
    task3 = Task("study english")
    task3.move_to(Status.DONE)
    task3.move_to(Status.IN_PROGRESS)
    assert task3.completed_at is None and task3.status == Status.IN_PROGRESS


def test_empty_task_name_not_allowed():
    with pytest.raises(ValueError):
        Task("")


def test_space_task_name_not_allowed():
    with pytest.raises(ValueError):
        Task("    ")


def test_name_is_stripped():
    task = Task("  buy milk  ")
    assert task.name == "buy milk"


def test_no_deadline_date():
    task = Task("buy milk")
    assert not task.is_overdue(today=date(2026, 12, 20))


def test_deadline_is_down():
    task = Task("buy milk", due_date=date(2026, 12, 20))
    assert task.is_overdue(today=date(2026, 12, 21))


def test_deadline_is_last_day():
    task = Task("buy milk", due_date=date(2026, 12, 20))
    assert not task.is_overdue(today=date(2026, 12, 20))


def test_deadline_is_on_next_day():
    task = Task("buy milk", due_date=date(2026, 12, 21))
    assert not task.is_overdue(today=date(2026, 12, 20))


def test_deadline_is_over_with_task_done():
    task = Task("buy milk", status=Status.DONE, due_date=date(2026, 12, 20))
    assert not task.is_overdue(today=date(2026, 12, 21))
