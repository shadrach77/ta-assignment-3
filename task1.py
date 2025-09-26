import datetime

def days_until_birthday(month, day):
  today = datetime.date.today()
  birthday = datetime.date(today.year, month, day)
  if (today > birthday):
    birthday = datetime.date(today.year + 1, month, day)
  days_left = birthday - today
  return days_left.days



print(f'Number of days to birthday: {days_until_birthday(9, 27)}')

def birthday_message(name, month, day):
  print(f"Hello {name}! Your birthday is in {days_until_birthday(month, day)} days.")

name = input('Please enter your name: ')
month = int(input('Please enter your birth month: '))
date = int(input('Please enter your birth date: '))

birthday_message(name, month, date)