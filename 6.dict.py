# 字典 key : value
# person = {'name':'蔡徐坤', 'age':'18', 'city':'温州'}
person = {
    'name':'蔡徐坤',
    'age':'18',
    'city':'温州'
}

# print(person['name'])

print(person.keys())
# 面向对象编程语言，前面是类，后面是方法，可以理解为一个写在后面的函数；字典这个类内置了一个方法keys()
print(person.values())
print(person.items())
# dict_items([('name'3,'蔡徐坤'),('age','18'),('city','杭州')])

for x,y in person.items():
    print(x,':',y)