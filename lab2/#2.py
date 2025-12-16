# TODO Напишите функцию find_common_participants
def find_common_participants(first_group, second_group, separator=","):
    """
    Функция находит общих участников двух групп.

    :param first_group: строка с участниками первой группы
    :param second_group: строка с участниками второй группы
    :param separator: разделитель между фамилиями (по умолчанию запятая)
    :return: список общих участников, отсортированный по алфавиту
    """

    # 1. Разбиваем строку первой группы на список фамилий
    first_group_list = first_group.split(separator)

    # 2. Разбиваем строку второй группы на список фамилий
    second_group_list = second_group.split(separator)

    # 3. Преобразуем списки во множества
    # Множества удобны для поиска общих элементов
    first_group_set = set(first_group_list)
    second_group_set = set(second_group_list)

    # 4. Находим пересечение множеств (общих участников)
    common_participants_set = first_group_set & second_group_set

    # 5. Сортируем результат и превращаем обратно в список
    common_participants_list = sorted(common_participants_set)

    # 6. Возвращаем результат
    return common_participants_list

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

# TODO Провеьте работу функции с разделителем отличным от запятой
result = find_common_participants(
    participants_first_group,
    participants_second_group,
    separator="|"
)

print(result)