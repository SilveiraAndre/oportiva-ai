
import pytest

from oportiva_ai.services import vacancy_service


def test_list_vacancies(monkeypatch):
    expected = [{"vacancy_id": 1, "job_title": "Data Analyst"}]

    monkeypatch.setattr(
        vacancy_service,
        "get_all_vacancies",
        lambda: expected
    )

    assert vacancy_service.list_vacancies() == expected


def test_register_vacancy(monkeypatch):
    monkeypatch.setattr(
        vacancy_service,
        "create_vacancy",
        lambda **kwargs: 1
    )

    result = vacancy_service.register_vacancy(
        company_id=1,
        job_title=" Data Analyst "
    )

    assert result == 1


def test_register_vacancy_without_title():
    with pytest.raises(ValueError):
        vacancy_service.register_vacancy(
            company_id=1,
            job_title=" "
        )


def test_register_vacancy_with_negative_salary():
    with pytest.raises(ValueError):
        vacancy_service.register_vacancy(
            company_id=1,
            job_title="Data Analyst",
            salary=-100
        )


def test_edit_vacancy(monkeypatch):
    monkeypatch.setattr(
        vacancy_service,
        "update_vacancy",
        lambda **kwargs: 1
    )

    result = vacancy_service.edit_vacancy(
        vacancy_id=1,
        company_id=1,
        job_title="Senior Data Analyst"
    )

    assert result == 1


def test_remove_vacancy(monkeypatch):
    monkeypatch.setattr(
        vacancy_service,
        "delete_vacancy",
        lambda vacancy_id: 1
    )

    assert vacancy_service.remove_vacancy(1) == 1
