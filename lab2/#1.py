# TODO Напишите функцию для поиска индекса товара
def find_first_item_index(items_list, item_to_find):
    """
    Функция ищет индекс первого вхождения товара в списке.

    :param items_list: список товаров (list)
    :param item_to_find: товар, который нужно найти (str)
    :return: индекс первого вхождения или None
    """

# Перебираем список по индексам
    for index in range(len(items_list)):
        # Получаем товар по текущему индексу
        current_item = items_list[index]

        # Проверяем: совпадает ли текущий товар с искомым
        if current_item == item_to_find:
            # Если совпадение найдено — возвращаем индекс
            return index

    # Если цикл закончился и товар не найден
    return None

items_list = ['яблоко', 'банан', 'апельсин', 'груша', 'киви', 'банан']

for find_item in ['банан', 'груша', 'персик']:
    index_item = find_first_item_index(items_list, find_item) # TODO Вызовите функцию, что получить индекс товара
    if index_item is not None:
        print(f"Первое вхождение товара '{find_item}' имеет индекс {index_item}.")
    else:
        print(f"Товар '{find_item}' не найден в списке.")
