print('welcome to the interactive personal data collector!')
name=input('please enter your name')
age=int(input('please enter your age'))
height=float(input ('please enter your height'))
currentyear=2026
birthyear=currentyear-age
favouritenumber=int(input('please enter your favourite number'))
print("name:",name,(type(name),id(name)))
print("age:",age,(type(age),id(age)))
print("height:",height,(type(height),id(height)))
print("favouritenumber:",favouritenumber,(type(favouritenumber),id(favouritenumber)))
print('you birthyear year is approx ',birthyear)
print('Thank you for using the personal data collector.goodbye!') 