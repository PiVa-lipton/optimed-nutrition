from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class Diet:
    code: str
    title: str
    max_calories: int

    def __post_init__(self) -> None:
        if not self.code.strip():
            raise ValueError("Код дієти не може бути порожнім")
        if self.max_calories <= 0:
            raise ValueError("Максимальна калорійність повинна бути додатною")


@dataclass(frozen=True)
class Dish:
    name: str
    calories: int
    allowed_diets: frozenset[Diet]

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Назва страви не може бути порожньою")
        if self.calories <= 0:
            raise ValueError("Калорійність страви повинна бути додатною")
        if not self.allowed_diets:
            raise ValueError("Страва повинна бути сумісна хоча б з однією дієтою")

    def is_compatible_with(self, diet: Diet) -> bool:
        return diet in self.allowed_diets


@dataclass
class Patient:
    patient_id: str
    full_name: str
    ward: str
    diet: Diet | None = None
    diet_assigned_on: date | None = None

    def assign_diet(self, diet: Diet, current_date: date) -> None:
        self.diet = diet
        self.diet_assigned_on = current_date
