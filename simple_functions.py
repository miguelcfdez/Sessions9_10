# def <name of the function> (parameter(s)):
    # BODY of the function

def greeting():
    """
    Prints greeting in multiple languages
    :return: None
    """                # This is a doc string --> To explain what u wanna do. IMPORTANT!!
    print("hello")
    print("hola")
    print("bonjour")
    print("salem")
    print("bom dia")

# For now, we just defined the function, but to run it, we need to CALL it.

greeting()
greeting()

for _ in range(3): # more fancy way to call a function multiple times
    greeting()

# the good thing about functions is that if u have to change something u just change it once, not everytime u code it

def enhanced_greeting(name):
    """
    Prints greeting in multiple languages
    :param name: the name of the person to greet
    :return: None
    """
    print("hello", name)
    print("hola", name)
    print("bonjour", name)
    print("salem", name)
    print("bom dia", name)

enhanced_greeting("Miguel")

print(help(enhanced_greeting))

def enhanced_greeting2(name):
    """
    Returns greeting in multiple languages
    :param name: the name of the person to greet
    :return: str
    """
    message = ""
    message += f"hello {name}\n"
    message += f"hola {name}\n"
    message += f"bonjour {name}\n"
    message += f"salem {name}\n"
    message += f"bom dia {name}\n"
    return message
    print("hello", name)
    print("hola", name)
    print("bonjour", name)
    print("salem", name)
    print("bom dia", name)

result = enhanced_greeting2("Miguel")
result = result.replace("Miguel", "Miguelito")
print("The greetings are:", result)

# the first function prints; the second function returns.

