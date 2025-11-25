#! /usr/bin/env python3

from birthdays import return_birthday

return_birthday('Albert Einstein')
return_birthday('Alan Turing')

from birthdays import return_birthday, add_birthday_entry

birthdays = {
    'Albert Einstein': '03/14/1879',
    'Benjamin Franklin': '01/17/1706',
    'Ada Lovelace': '12/10/1815',
    'Donald Trump': '06/14/1946',
    'Rowan Atkinson': '01/6/1955'
}

if __name__ == '__main__':
    # Adding the new entries as requested in the lab
    add_birthday_entry(birthdays, 'Erling Haaland', '07/21/2000')
    add_birthday_entry(birthdays, 'Albert Gore', '03/31/1948')
    add_birthday_entry(birthdays, 'Elizabeth Bowes-Lyon', '08/04/1900')

    # You can print them to check if it worked
    print(birthdays)