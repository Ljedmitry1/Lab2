import csv, random
import xml.etree.ElementTree as ET


with open('lab2/books.csv', encoding='cp1251') as f:
    rows = list(csv.DictReader(f, delimiter=';'))

title_key = 'Название'
author_key = 'Автор'
date_key = 'Дата поступления'
l = [r for r in rows if int(r[date_key].split('.')[-1].split()[0]) < 2016]

count = sum(len(r[title_key]) > 30 for r in l)
print("1 задание:", count)
print()

author = input("поиск по автору:")
filtered = []
for r in l:
    try:
        if author in r[author_key]:
            filtered.append(r)
    except:
        pass
print('2 задание:', len(filtered))

for r in filtered[:3]:
    print(r[author_key], r[title_key], r[date_key])
print()
bibs = random.sample(l, 20)
with open('bibliography.txt', 'w', encoding='utf-8') as f:
    for i, b in enumerate(bibs, 1):
        f.write(f"{i}. {b[author_key]}. {b[title_key]} - {b[date_key]}\n")
print('3 задание записано!')

tree = ET.parse('lab2/currency.xml')
root = tree.getroot()
l_name = []
l_value = []
for val in root.findall('.//Valute'):
    l_name.append(val.find('Name').text)
    l_value.append(val.find('Value').text)
print()
print('4 задание:')
print(l_name)
print()
print(l_value)