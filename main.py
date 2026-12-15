from datetime import date
from nutrition.models import Diet, Dish, Patient
from nutrition.menu import DailyMenu, IncompatibleDietError


def main() -> None:
    current_date = date(2026, 12, 15)

    diet_5 = Diet(code="Стіл № 5", title="Щадна печінкова дієта", max_calories=2400)
    diet_9 = Diet(code="Стіл № 9", title="Діабетична дієта без цукру", max_calories=2200)

    oatmeal = Dish(
        name="Вівсяна каша на воді",
        calories=210,
        allowed_diets=frozenset({diet_5, diet_9}),
    )
    steamed_cutlet = Dish(
        name="Парова куряча котлета з гречкою",
        calories=430,
        allowed_diets=frozenset({diet_5, diet_9}),
    )
    sweet_bun = Dish(
        name="Здобна булочка з повидлом",
        calories=380,
        allowed_diets=frozenset({diet_5}),
    )

    patient = Patient(patient_id="P-104", full_name="Мельник Тарас Іванович", ward="304-Б")

    print("=== Юз-кейс 1: Призначення дієти пацієнту ===")
    patient.assign_diet(diet_9, current_date=current_date)
    print(
        f"Пацієнту {patient.full_name} призначено дієту "
        f"«{patient.diet.code}» від {patient.diet_assigned_on.isoformat()}\n"  # type: ignore[union-attr]
    )

    print("=== Юз-кейс 2: Додавання сумісних страв у меню дня ===")
    menu = DailyMenu(menu_date=current_date, patient=patient)
    menu.add_dish(oatmeal, current_date=current_date)
    menu.add_dish(steamed_cutlet, current_date=current_date)
    print(f"Успішно додано {len(menu.dishes)} страви до меню.\n")

    print("=== Демонстрація порушення правила сумісності ===")
    try:
        menu.add_dish(sweet_bun, current_date=current_date)
    except IncompatibleDietError as err:
        print(f"Помилка валідації: {err}\n")

    print("=== Юз-кейс 3: Відображення меню пацієнта ===")
    print(menu.format_menu())


if __name__ == "__main__":
    main()
