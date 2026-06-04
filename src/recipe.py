import typing
from .ingredient import Ingredient

class Recipe:
    def __init__(self, title: str, ingredients: typing.List[Ingredient] = None):
        self.title = title
        self._ingredients: typing.Dict[typing.Tuple[str, str], Ingredient] = {}
        
        if ingredients:
            for ing in ingredients:
                self.add_ingredient(ing)
    
    def add_ingredient(self, ingredient: Ingredient) -> None:
        key = (ingredient.name, ingredient.unit)
        if key in self._ingredients:
            self._ingredients[key].quantity += ingredient.quantity
        else:
            self._ingredients[key] = ingredient
    
    @staticmethod
    def is_valid_ratio(ratio: float) -> bool:
        try:
            return ratio > 0
        except TypeError:
            return False
    
    def scale(self, ratio: float) -> 'Recipe':
        if not self.is_valid_ratio(ratio):
            raise ValueError("Коэффициент масштабирования должен быть положительным")
        
        scaled_ingredients = []
        for ing in self._ingredients.values():
            scaled_ingredients.append(
                Ingredient(ing.name, ing.quantity * ratio, ing.unit)
            )
        return Recipe(self.title, scaled_ingredients)
    
    def __len__(self) -> int:
        return len(self._ingredients)
    
    def __str__(self) -> str:
        result = f"Рецепт: {self.title}\n"
        for ing in self._ingredients.values():
            result += f"  - {ing}\n"
        return result