
import pytest

from oportiva_ai.services import company_service


def test_list_companies(monkeypatch):
    expected = [{"company_id": 1, "company_name": "Test Company"}]

    monkeypatch.setattr(
        company_service,
        "get_all_companies",
        lambda: expected
    )

    assert company_service.list_companies() == expected


def test_register_company(monkeypatch):
    def mock_create_company(**kwargs):
        assert kwargs["company_name"] == "Test Company"
        return 1

    monkeypatch.setattr(
        company_service,
        "create_company",
        mock_create_company
    )

    result = company_service.register_company(
        company_name=" Test Company "
    )

    assert result == 1


def test_register_company_without_name():
    with pytest.raises(ValueError):
        company_service.register_company(company_name=" ")


def test_edit_company(monkeypatch):
    monkeypatch.setattr(
        company_service,
        "update_company",
        lambda **kwargs: 1
    )

    result = company_service.edit_company(
        company_id=1,
        company_name="Updated Company"
    )

    assert result == 1


def test_remove_company(monkeypatch):
    monkeypatch.setattr(
        company_service,
        "delete_company",
        lambda company_id: 1
    )

    assert company_service.remove_company(1) == 1
