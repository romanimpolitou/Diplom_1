from unittest.mock import Mock

import pytest

from burger import Burger


class TestBurger:


    
    def test_burger_init_bun_is_none(self): # При инициализации булка по умолчанию равна None
        burger = Burger()
        assert burger.bun is None

    def test_burger_init_ingredients_list_is_empty(self): # При инициализации список ингредиентов пустой
        burger = Burger()
        assert len(burger.ingredients) == 0

    def test_set_buns_assigns_bun(self): # Проверка выбора булки
        mock_bun = Mock()
        mock_bun.get_name.return_value = "Test bun"
        mock_bun.get_price.return_value = 50.0
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    def test_add_ingredient_increases_ingredients_count_by_one(self): # После добавления одного ингредиента длина списка ингредиентов равна 1
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 120.0
        mock_ingredient.get_name.return_value = 'chicken'
        mock_ingredient.get_type.return_value = 'FILLING'
        burger = Burger()
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1


    def test_add_ingredient_appends_the_given_ingredient(self): # В список ингредиентов действительно добавляется именно тот объект, который передали
        mock_ingredient = Mock()
        mock_ingredient.get_price.return_value = 120.0
        mock_ingredient.get_name.return_value = 'chicken'
        mock_ingredient.get_type.return_value = 'FILLING'
        burger = Burger()
        burger.add_ingredient(mock_ingredient)
        assert burger.ingredients[0] is mock_ingredient

    @pytest.mark.parametrize("count", [1, 2, 5])
    def test_add_ingredient_multiple_times(self, count): # Проверяем, что при многократном добавлении длина списка соответствует количеству вызовов
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = 'FILLING'
        mock_ingredient.get_name.return_value = 'chicken'
        mock_ingredient.get_price.return_value = 120.0
        burger = Burger()
        if count == 1:
            burger.add_ingredient(mock_ingredient)
        elif count == 2:
            burger.add_ingredient(mock_ingredient)
            burger.add_ingredient(mock_ingredient)
        elif count == 5:
            burger.add_ingredient(mock_ingredient)
            burger.add_ingredient(mock_ingredient)
            burger.add_ingredient(mock_ingredient)
            burger.add_ingredient(mock_ingredient)
            burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == count

    def test_remove_ingredient_removes_by_index(self): # Проверка удаления ингредиента по индексу (позитивный сценарий)
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = 'FILLING'
        mock_ingredient.get_name.return_value = 'chicken'
        mock_ingredient.get_price.return_value = 120.0
        burger = Burger()
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 0

    @pytest.mark.parametrize("index", [-1, 0, 100])
    def test_remove_ingredient_raises_index_error(self, index): # При попытке удалить по несуществующему индексу должен быть IndexError (негативный сценарий)
        burger = Burger()
        try:
            burger.remove_ingredient(index)
            assert False, f"Ожидался IndexError при index={index}, но исключение не возникло"
        except IndexError:
            assert True

    def test_move_ingredient_shifts_order(self): # Проверка перемещения: порядок элементов должен измениться
        ingredient1 = Mock()
        ingredient2 = Mock()
        ingredient3 = Mock()
        burger = Burger()
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)
        burger.move_ingredient(2, 0)
        assert burger.ingredients == [ingredient3, ingredient1, ingredient2]

    
    @pytest.mark.parametrize("from_idx,to_idx", [
        (0, 1),
        (1, 0),
        (2, 0),
    ])
    def test_move_ingredient_changes_order(self, from_idx, to_idx): # Для разных пар индексов перемещение реально меняет порядок списка
        burger = Burger()
        ingredient1 = Mock()
        ingredient2 = Mock()
        ingredient3 = Mock()
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)
        original_order = [ingredient1, ingredient2, ingredient3]
        burger.move_ingredient(from_idx, to_idx)
        assert burger.ingredients != original_order


    @pytest.mark.parametrize("from_idx,to_idx", [
        (0, 1),
        (1, 0),
        (2, 0),
    ])
    def test_move_ingredient_does_not_change_ingredients_count(self, from_idx, to_idx): # Перемещение ингредиента не меняет общее количество элементов в списке
        burger = Burger()
        ingredient1 = Mock()
        ingredient2 = Mock()
        ingredient3 = Mock()
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.add_ingredient(ingredient3)
        burger.move_ingredient(from_idx, to_idx)
        assert len(burger.ingredients) == 3

    def test_move_ingredient_invalid_source_index_raises(self): # Попытка перемещения по несуществующему индексу должна вызвать IndexError
        burger = Burger()
        try:
            burger.move_ingredient(5, 0)
            assert False, "Ожидался IndexError, но исключение не возникло"
        except IndexError:
            assert True
        

    @pytest.mark.parametrize(
        "bun_price,ing_prices,expected",
        [
            (50.0, [], 100.0),
            (50.0, [10.0], 110.0),
            (100.0, [20.0, 30.0], 250.0),
        ]
    )
    def test_get_price_calculates_correctly(self, bun_price, ing_prices, expected): # Проверка корректного расчёта цены при валидных данных
        burger = Burger()
        mock_bun = Mock()
        mock_bun.get_price.return_value = bun_price
        burger.set_buns(mock_bun)
        for price in ing_prices:
            mock_ing = Mock()
            mock_ing.get_price.return_value = price
            burger.add_ingredient(mock_ing)
        assert burger.get_price() == expected

    def test_get_price_raises_attribute_error_if_bun_is_none(self): # Если булка не установлена, get_price должен упасть с AttributeError
        burger = Burger()
        try:
            burger.get_price()
            assert False, "Ожидался AttributeError, но исключение не возникло"
        except AttributeError:
            assert True


    def test_get_receipt_without_ingredients(self): # Проверка корректного чека без ингредиентов
        mock_bun = Mock()
        mock_bun.get_name.return_value = 'Classic bun'
        mock_bun.get_price.return_value = 100.0
        burger = Burger()
        burger.set_buns(mock_bun)
        expected_receipt = (
            "(==== Classic bun ====)\n"
            "(==== Classic bun ====)\n"
            "\n"
            "Price: 200.0"
        )
        assert burger.get_receipt() == expected_receipt

    
    def test_get_receipt_with_one_ingredient(self): # Проверка корректного чека с одним ингредиентом
        mock_bun = Mock()
        mock_bun.get_name.return_value = 'Classic bun'
        mock_bun.get_price.return_value = 100.0
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = 'FILLING'
        mock_ingredient.get_name.return_value = 'chicken'
        mock_ingredient.get_price.return_value = 50.0
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_receipt = (
            "(==== Classic bun ====)\n"
            "= filling chicken =\n"
            "(==== Classic bun ====)\n"
            "\n"
            "Price: 250.0"
        )
        assert burger.get_receipt() == expected_receipt

    def test_get_receipt_with_multiple_ingredients(self): # Проверка корректного чека с несколькими ингредиентами
        mock_bun = Mock()
        mock_bun.get_name.return_value = 'Classic bun'
        mock_bun.get_price.return_value = 100.0
        ingredient1 = Mock()
        ingredient1.get_type.return_value = 'FILLING'
        ingredient1.get_name.return_value = 'chicken'
        ingredient1.get_price.return_value = 50.0
        ingredient2 = Mock()
        ingredient2.get_type.return_value = 'SAUCE'
        ingredient2.get_name.return_value = 'spicy'
        ingredient2.get_price.return_value = 20.0
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        expected_receipt = (
            "(==== Classic bun ====)\n"
            "= filling chicken =\n"
            "= sauce spicy =\n"
            "(==== Classic bun ====)\n"
            "\n"
            "Price: 270.0"
        )
        assert burger.get_receipt() == expected_receipt