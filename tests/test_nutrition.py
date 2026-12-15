from datetime import date
import pytest
from nutrition.models import Diet, Dish, Patient
from nutrition.menu import DailyMenu, IncompatibleDietError


@pytest.fixture
def sample_diets() -> tuple[Diet, Diet]:
    diet_5 = Diet(code="Стіл № 5", title="Печінкова", max_calories=2400)
    diet_9 = Diet(code="Стіл № 9", title="Діабетична", max_calories=2200)
    return diet_5, diet_9


def test_assign_diet_to_patient(sample_diets: tuple[Diet, Diet]) -> None:
    _, diet_9 = sample_diets
    patient = Patient(patient_id="P-101", full_name="Коваленко Олена", ward="201")
    today = date(2026, 12, 15)

    patient.assign_diet(diet_9, current_date=today)

    assert patient.diet == diet_9
    assert patient.diet_assigned_on == today


def test_add_compatible_dish_to_daily_menu(sample_diets: tuple[Diet, Diet]) -> None:
    diet_5, diet_9 = sample_diets
    patient = Patient(patient_id="P-102", full_name="Бондаренко Андрій", ward="202")
    today = date(2026, 12, 15)
    patient.assign_diet(diet_9, current_date=today)

    dish = Dish(
        name="Овочевий суп-пюре",
        calories=180,
        allowed_diets=frozenset({diet_5, diet_9}),
    )
    menu = DailyMenu(menu_date=today, patient=patient)
    menu.add_dish(dish, current_date=today)

    assert len(menu.dishes) == 1
    assert menu.dishes[0] == dish
    assert menu.total_calories() == 180


def test_show_patient_menu(sample_diets: tuple[Diet, Diet]) -> None:
    diet_5, _ = sample_diets
    patient = Patient(patient_id="P-103", full_name="Савчук Діана", ward="105")
    today = date(2026, 12, 15)
    patient.assign_diet(diet_5, current_date=today)

    dish_1 = Dish("Рисова каша", 240, frozenset({diet_5}))
    dish_2 = Dish("Запечене яблуко", 110, frozenset({diet_5}))
    menu = DailyMenu(menu_date=today, patient=patient)
    menu.add_dish(dish_1, current_date=today)
    menu.add_dish(dish_2, current_date=today)

    report = menu.format_menu()

    assert "Савчук Діана" in report
    assert "Стіл № 5" in report
    assert "Рисова каша — 240 ккал" in report
    assert "Запечене яблуко — 110 ккал" in report
    assert "Усього калорій: 350 ккал" in report


def test_incompatible_dish_raises_error(sample_diets: tuple[Diet, Diet]) -> None:
    diet_5, diet_9 = sample_diets
    patient = Patient(patient_id="P-104", full_name="Мельник Тарас", ward="304")
    today = date(2026, 12, 15)
    patient.assign_diet(diet_9, current_date=today)

    forbidden_dish = Dish(
        name="Манна каша з цукром",
        calories=320,
        allowed_diets=frozenset({diet_5}),
    )
    menu = DailyMenu(menu_date=today, patient=patient)

    with pytest.raises(IncompatibleDietError):
        menu.add_dish(forbidden_dish, current_date=today)

    assert len(menu.dishes) == 0


def test_boundary_single_allowed_diet_and_exact_menu_date(
    sample_diets: tuple[Diet, Diet]
) -> None:
    _, diet_9 = sample_diets
    patient = Patient(patient_id="P-105", full_name="Руденко Галина", ward="112")
    exact_date = date(2026, 12, 15)
    patient.assign_diet(diet_9, current_date=exact_date)

    boundary_dish = Dish(
        name="Гречана каша без масла",
        calories=195,
        allowed_diets=frozenset({diet_9}),
    )
    menu = DailyMenu(menu_date=exact_date, patient=patient)
    menu.add_dish(boundary_dish, current_date=exact_date)

    assert menu.dishes == (boundary_dish,)
    assert menu.total_calories() == 195


def test_boundary_next_day_rejected(sample_diets: tuple[Diet, Diet]) -> None:
    _, diet_9 = sample_diets
    patient = Patient(patient_id="P-106", full_name="Остапчук Петро", ward="114")
    menu_date = date(2026, 12, 15)
    next_day = date(2026, 12, 16)
    patient.assign_diet(diet_9, current_date=menu_date)

    dish = Dish("Салат зі свіжої капусти", 90, frozenset({diet_9}))
    menu = DailyMenu(menu_date=menu_date, patient=patient)

    with pytest.raises(ValueError):
        menu.add_dish(dish, current_date=next_day)
