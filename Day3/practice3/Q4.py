"""
Q4. Café menu

Write two functions to read a cafe's menu from a text file (menu.txt) and return a list of menu.

* menu - returns list of lists
* reverse_menu - returns a list of strings in reverse order

print("menu.txt \n")
with open("menu.txt",'r') as menu_txt:
    print(menu_txt.read())

menu.txt

Americano 3.66 4.11 4.56
CafeLatte 4.11 4.56 5.00
CafeMocha 4.55 5.00 5.45
DecafeCaffeLatte 4.38 4.82


menu('menu.txt')

>[['Americano', '3.66', '4.11', '4.56'],
  ['CafeLatte', '4.11', '4.56', '5.00'],
  ['CafeMocha', '4.55', '5.00', '5.45'],
  ['DecafeCaffeLatte', '4.38', '4.82']

reverse_menu('menu.txt')

>['DecafeCaffeLatte 4.38 4.82',
  'CafeMocha 4.55 5.00 5.45',
  'CafeLatte 4.11 4.56 5.00',
  'Americano 3.66 4.11 4.56']

"""

def menu(filename : str) -> list[list]:
    # Write your code here
    open_lst=[]
    with open(filename, "r") as menu_txt:
        for line in menu_txt:
            c_line=line.strip()
            inner_lst=" ".split(c_line)
            open_lst.append(inner_lst)
    return open_lst

print(menu("menu.txt"))

def reverse_menu(filename : str) -> list[str]:
    reverse_lst=[]
    with open(filename, "r") as menu_txt:
        for line in menu_txt:
            st_line=line.strip()
            reverse_lst.append(st_line)
            reverse_lst=reverse_lst.reverse()
    return reverse_lst


# def reverse_menu(filename: str) -> list:
    # Write your code here
