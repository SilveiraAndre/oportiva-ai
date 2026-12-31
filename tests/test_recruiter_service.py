
import pytest

from oportiva_ai.services import recruiter_service


def test_list_recruiters(monkeypatch):
    expected = [{"recruiter_id": 1, "first_name": "John"}]

    monkeypatch.setattr(
        recruiter_service,
        "get_all_recruiters",
        lambda: expected
    )

    assert recruiter_service.list_recruiters() == expected


def test_register_recruiter(monkeypatch):
    monkeypatch.setattr(
        recruiter_service,
        "create_recruiter",
        lambda **kwargs: 1
    )

    result = recruiter_service.register_recruiter(
        company_id=1,
        first_name=" John ",
        last_name=" Smith "
    )

    assert result == 1


def test_register_recruiter_without_first_name():
    with pytest.raises(ValueError):
        recruiter_service.register_recruiter(
            company_id=1,
            first_name=" ",
            last_name="Smith"
        )


def test_edit_recruiter(monkeypatch):
    monkeypatch.setattr(
        recruiter_service,
        "update_recruiter",
        lambda **kwargs: 1
    )

    result = recruiter_service.edit_recruiter(
        recruiter_id=1,
        company_id=1,
        first_name="John",
        last_name="Smith"
    )

    assert result == 1


def test_remove_recruiter(monkeypatch):
    monkeypatch.setattr(
        recruiter_service,
        "delete_recruiter",
        lambda recruiter_id: 1
    )

    assert recruiter_service.remove_recruiter(1) == 1
