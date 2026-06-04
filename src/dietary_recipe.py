from typing import Optional
from .recipe import Recipe
from .ingredient import Ingredient

class DietaryRecipe(Recipe):
    def __init__(self, title: str, diet_type: str, ingredients: Optional[list[Ingredient]] = None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type
    
    def scale(self, ratio: float) -> 'DietaryRecipe':
        scaled_recipe = super().scale(ratio)
        ingredients = list(scaled_recipe._ingredients.values())
        return DietaryRecipe(self.title, self.diet_type, ingredients)
    
    def __str__(self) -> str:
        return f"[{self.diet_type}] {super().__str__()}"