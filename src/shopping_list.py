import typing
from .ingredient import Ingredient
from .recipe import Recipe

class ShoppingList:
    def __init__(self):
        self._items: typing.List[typing.Tuple[Ingredient, str]] = []
    
    def add_recipe(self, recipe: Recipe, portions: float) -> None:
        if portions <= 0:
            raise ValueError("Количество порций должно быть положительным")
        
        scaled_recipe = recipe.scale(portions)
        for ingredient in scaled_recipe._ingredients.values():
            self._items.append((ingredient, recipe.title))
    
    def remove_recipe(self, title: str) -> None:
        self._items = [(ing, t) for ing, t in self._items if t != title]
    
    def get_list(self) -> typing.List[Ingredient]:
        totals: typing.Dict[typing.Tuple[str, str], float] = {}
        
        for ingredient, _ in self._items:
            key = (ingredient.name, ingredient.unit)
            totals[key] = totals.get(key, 0) + ingredient.quantity
        
        result = []
        for (name, unit), quantity in totals.items():
            result.append(Ingredient(name, quantity, unit))
        
        result.sort(key=lambda x: x.name)
        return result
    
    def __add__(self, other: 'ShoppingList') -> 'ShoppingList':
        new_list = ShoppingList()
        new_list._items = self._items.copy() + other._items.copy()
        return new_list