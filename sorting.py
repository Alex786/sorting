'''
sorting.py
Alexander Brown
HW 15 Sorting
10-29-23
'''

def mySort(L):
    '''
    Odd Numbers are x%2==1
    Even Number are x%2==0
    -x is used to sort odd numbers first
    x is used to sort even numbers after odd numbers
    List is then reversed
    '''
    L.sort(reverse=True, key=lambda x: (x % 2, -x if x % 2 == 1 else x))