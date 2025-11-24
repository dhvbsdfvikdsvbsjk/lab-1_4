import collections

def count_common_elements(*lists):
  """
  Принимает любое количество списков и возвращает словарь,
  где ключ - элемент, а значение - количество его вхождений
  во всех списках вместе взятых.
  """
  all_elements = []
  for lst in lists:
    all_elements.extend(lst)
  return dict(collections.Counter(all_elements))

# Пример использования:
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
list3 = [5, 6, 7, 8, 9]

result = count_common_elements(list1, list2, list3)
print(result)
