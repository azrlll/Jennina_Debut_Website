# Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('Friday, February 5, 2027 at 3:00 PM', 'Friday, February 5, 2027 at 4:00 PM')
html = html.replace('FEBRUARY 5, 2027 | FRIDAY | 3:00 PM', 'FEBRUARY 5, 2027 | FRIDAY | 4:00 PM')
html = html.replace('February 5, 2027, Friday, 3:00 PM', 'February 5, 2027, Friday, 4:00 PM')
html = html.replace('<span class="save-date-time">3:00 PM</span>', '<span class="save-date-time">4:00 PM</span>')
html = html.replace('February 5, 2027 at 3:00 PM', 'February 5, 2027 at 4:00 PM')
html = html.replace('arrive before 3:00 PM', 'arrive before 4:00 PM')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print('Updated index.html!')

# Update js/main.js
with open('js/main.js', 'r', encoding='utf-8') as f:
    js = f.read()

js = js.replace('February 5, 2027 at 3:00 PM', 'February 5, 2027 at 4:00 PM')
js = js.replace("new Date('2027-02-05T15:00:00+08:00')", "new Date('2027-02-05T16:00:00+08:00')")

with open('js/main.js', 'w', encoding='utf-8') as f:
    f.write(js)
print('Updated js/main.js!')

# Update test_invitation.py
with open('test_invitation.py', 'r', encoding='utf-8') as f:
    test = f.read()

test = test.replace('"text=3:00 PM"', '"text=4:00 PM"')
test = test.replace("'3:00 PM'", "'4:00 PM'")

with open('test_invitation.py', 'w', encoding='utf-8') as f:
    f.write(test)
print('Updated test_invitation.py!')
