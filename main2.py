# Team Checker - Third Quarter
from pyscript import display, document


def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display(f'Not eligible: student is not registered for Intramurals. Please ask your PE teacher regarding the online registraton.', target='output')
    elif clearance != 'cleared':
        display(f'Not eligible: medical clearance required. Go to the clinic and secure your clearance.', target='output')
    elif section == 'emerald':
        display(f'Congratulations! You are part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="red bulldogs.jpg" width="400" height="400">'
    elif section == 'ruby':
        display(f'Congratulations! You are part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="blue bears.jpg"  width="400" height="400">'
    elif section == 'sapphire':
        display(f'Congratulations! You are part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="yellow tigers.jpg"  width="400" height="400">'
    else: 
        display(f'Congratulations! You are part of the ...', target='output')
        document.getElementById("image").innerHTML = '<img src="green hornets.jpg"  width="400" height="400">'