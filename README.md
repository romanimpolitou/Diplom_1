## Задание 1: Юнит-тесты

### Автотесты для проверки программы, которая помогает заказать бургер в Stellar Burgers

### Реализованные сценарии

Созданы юнит-тесты, покрывающие класс `Burger`

Проверками покрыты методы:
`set_buns`
`add_ingredient`
`remove_ingredient`
`move_ingredient`
`get_price`
`get_receipt`

Процент покрытия 100% (отчет: `htmlcov/index.html`)

### Запуск автотестов

**Запуск автотестов и создание HTML-отчета о покрытии**

>  `$ pytest --cov=burger --cov-report=html`
