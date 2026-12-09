day = int(input("Enter day :"))
month = int(input("Enter month :"))
year = int(input("Enter year :"))
dict = {0:"sun", 1:"mon", 2:"tue", 3:"wed", 4:"thu", 5:"fri", 6:"sat"}


def find_a():
    a = (14 - month)//12
    y = year - a
    m = month + (12*a) - 2
    d = (day + y + (y//4) - (y//100) + (y//400) + ((31*m)//12)) % 7
    for key, value in dict.items():
        if key == d:
            print(value)
find_a()
