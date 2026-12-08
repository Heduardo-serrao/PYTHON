
def greet(name):
    print(f"hello {name}?")
    print(f"how do you do {name}?")

greet("hedu") ##parametro: name / argumento: hedu


def life_in_weeks(age):     ## transforma quantidade de anos restantes 
    left_years = 90 - age   ## de vida em semanas considerando a espectativa de vida 90 anos 
    weeks = left_years * 52
    print(f"you have {weeks} weeks left.")
    
life_in_weeks(20)
life_in_weeks(40)
life_in_weeks(70)

def parameters2(name,age):
    print(f"name: {name}")
    print(f"age: {age}")

parameters2("hedu","19")