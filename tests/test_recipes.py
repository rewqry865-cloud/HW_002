import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.ingredient import Ingredient
from src.recipe import Recipe
from src.shopping_list import ShoppingList
from src.dietary_recipe import DietaryRecipe


class TestIngredient:
    def test_creation(self):
        ing = Ingredient("Мука", 500, "г")
        assert ing.name == "Мука"
        assert ing.quantity == 500
        assert ing.unit == "г"
    
    def test_str(self):
        ing = Ingredient("Мука", 500, "г")
        assert str(ing) == "Мука: 500.0 г"
    
    def test_eq_same_name_and_unit(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Мука", 1000, "г")
        assert ing1 == ing2
    
    def test_eq_different_name(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Соль", 500, "г")
        assert ing1 != ing2
    
    def test_eq_different_unit(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Мука", 500, "кг")
        assert ing1 != ing2


class TestRecipe:
    def setup_method(self):
        self.flour = Ingredient("Мука", 500, "г")
        self.water = Ingredient("Вода", 300, "мл")
        self.recipe = Recipe("Хлеб", [self.flour, self.water])
    
    def test_creation(self):
        assert self.recipe.title == "Хлеб"
        assert len(self.recipe) == 2
    
    def test_add_ingredient_new(self):
        salt = Ingredient("Соль", 10, "г")
        self.recipe.add_ingredient(salt)
        assert len(self.recipe) == 3
    
    def test_add_ingredient_existing_merges(self):
        more_flour = Ingredient("Мука", 200, "г")
        self.recipe.add_ingredient(more_flour)
        assert len(self.recipe) == 2
        
        ingredients = list(self.recipe._ingredients.values())
        flour_ing = next(i for i in ingredients if i.name == "Мука")
        assert flour_ing.quantity == 700
    
    def test_scale_returns_new_object(self):
        scaled = self.recipe.scale(2)
        assert scaled is not self.recipe
    
    def test_scale_multiplies_quantities(self):
        scaled = self.recipe.scale(2)
        scaled_ingredients = list(scaled._ingredients.values())
        flour_scaled = next(i for i in scaled_ingredients if i.name == "Мука")
        assert flour_scaled.quantity == 1000
    
    def test_scale_invalid_ratio_raises_error(self):
        with pytest.raises(ValueError):
            self.recipe.scale(0)
        with pytest.raises(ValueError):
            self.recipe.scale(-1)
    
    def test_len_returns_unique_ingredients_count(self):
        assert len(self.recipe) == 2
        self.recipe.add_ingredient(Ingredient("Мука", 100, "г"))
        assert len(self.recipe) == 2


class TestShoppingList:
    def setup_method(self):
        flour = Ingredient("Мука", 500, "г")
        sugar = Ingredient("Сахар", 200, "г")
        self.cake = Recipe("Торт", [flour, sugar])
        
        more_flour = Ingredient("Мука", 300, "г")
        self.bread = Recipe("Хлеб", [more_flour])
        
        self.shopping = ShoppingList()
    
    def test_add_recipe(self):
        self.shopping.add_recipe(self.cake, 2)
        result = self.shopping.get_list()
        assert len(result) == 2
        
        flour_item = next(i for i in result if i.name == "Мука")
        assert flour_item.quantity == 1000
    
    def test_add_recipe_invalid_portions_raises_error(self):
        with pytest.raises(ValueError, match="Количество порций должно быть положительным"):
            self.shopping.add_recipe(self.cake, 0)
    
    def test_remove_recipe_deletes_all_ingredients(self):
        self.shopping.add_recipe(self.cake, 1)
        self.shopping.add_recipe(self.bread, 1)
        assert len(self.shopping._items) == 3
        
        self.shopping.remove_recipe("Торт")
        assert len(self.shopping._items) == 1
        
        result = self.shopping.get_list()
        assert len(result) == 1
        assert result[0].name == "Мука"
        assert result[0].quantity == 300
    
    def test_remove_recipe_nonexistent_does_nothing(self):
        self.shopping.add_recipe(self.cake, 1)
        self.shopping.remove_recipe("Несуществующий")
        assert len(self.shopping._items) == 2
    
    def test_get_list_sums_same_ingredients(self):
        self.shopping.add_recipe(self.cake, 1)
        self.shopping.add_recipe(self.bread, 1)
        
        result = self.shopping.get_list()
        flour_item = next(i for i in result if i.name == "Мука")
        assert flour_item.quantity == 800
    
    def test_get_list_sorted_by_name(self):
        self.shopping.add_recipe(self.cake, 1)
        result = self.shopping.get_list()
        names = [i.name for i in result]
        assert names == sorted(names)
    
    def test_add_combines_two_shopping_lists(self):
        list1 = ShoppingList()
        list1.add_recipe(self.cake, 1)
        
        list2 = ShoppingList()
        list2.add_recipe(self.bread, 1)
        
        combined = list1 + list2
        assert len(combined.get_list()) == 2
        assert len(list1.get_list()) == 2
        assert len(list2.get_list()) == 1


class TestDietaryRecipe:
    def test_creation(self):
        flour = Ingredient("Мука", 500, "г")
        vegan_cake = DietaryRecipe("Веганский торт", "веган", [flour])
        
        assert vegan_cake.title == "Веганский торт"
        assert vegan_cake.diet_type == "веган"
        assert len(vegan_cake) == 1
    
    def test_scale_returns_dietary_recipe(self):
        flour = Ingredient("Мука", 500, "г")
        vegan_cake = DietaryRecipe("Веганский торт", "веган", [flour])
        
        scaled = vegan_cake.scale(2)
        assert isinstance(scaled, DietaryRecipe)
        assert scaled.diet_type == "веган"
    
    def test_str_includes_diet_type(self):
        flour = Ingredient("Мука", 500, "г")
        vegan_cake = DietaryRecipe("Веганский торт", "веган", [flour])
        
        assert "веган" in str(vegan_cake)