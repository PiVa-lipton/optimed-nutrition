from __future__ import annotations
from datetime import date
from nutrition.models import Diet, Dish, Patient


class IncompatibleDietError(Exception):
    def __init__(self, dish: Dish, diet: Diet) -> None:
        self.dish = dish
        self.diet = diet
        super().__init__(
            f"Страва «{dish.name}» несумісна з дієтою «{diet.code}» ({diet.title})"
        )


class DailyMenu:
    def __init__(self, menu_date: date, patient: Patient) -> None:
        if patient.diet is None:
            raise ValueError(
                f"Пацієнту {patient.full_name} не призначено дієту для формування меню"
            )
        self.menu_date: date = menu_date
        self.patient: Patient = patient
        self._dishes: list[Dish] = []

    @property
    def dishes(self) -> tuple[Dish, ...]:
        return tuple(self._dishes)

    def add_dish(self, dish: Dish, current_date: date) -> None:
        if current_date > self.menu_date:
            raise ValueError(
                f"Неможливо додати страву до меню за {self.menu_date.isoformat()} "
                f"після настання дати (поточна дата: {current_date.isoformat()})"
            )
        patient_diet = self.patient.diet
        if patient_diet is None or not dish.is_compatible_with(patient_diet):
            raise IncompatibleDietError(dish, patient_diet)  # type: ignore[arg-type]
        self._dishes.append(dish)

    def total_calories(self) -> int:
        return sum(dish.calories for dish in self._dishes)

    def format_menu(self) -> str:
        diet_label = (
            f"{self.patient.diet.code} ({self.patient.diet.title})"
            if self.patient.diet
            else "не призначена"
        )
        lines = [
            f"Меню дня на {self.menu_date.isoformat()} | "
            f"Пацієнт: {self.patient.full_name} (палата {self.patient.ward}) | "
            f"Дієта: {diet_label}"
        ]
        if not self._dishes:
            lines.append("  - Страви ще не додано")
        else:
            for idx, dish in enumerate(self._dishes, start=1):
                lines.append(f"  {idx}. {dish.name} — {dish.calories} ккал")
            lines.append(f"Усього калорій: {self.total_calories()} ккал")
        return "\n".join(lines)
