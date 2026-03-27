text=str(input("enter a string: "))
print("the string is: ",text)
print("the length of the string is: ",len(text))
print("the string in uppercase is: ",text.upper())
print("the string in lowercase is: ",text.lower())
reversed_text=text[::-1]
print("the reversed string is: ",reversed_text)
text+=" World"
print("the updated string is: ",text)
print("the string starts with 'Hello': ",text.startswith("Hello"))
print("the string ends with 'World': ",text.endswith("World"))
print("the string contains 'lo Wo': ", "lo Wo" in text)
# --- IGNORE ---
print("the string after replacing 'Hello' with 'Hi': ",text.replace("Hello","Hi"))
print("the string after removing spaces: ",text.replace(" ",""))
#operation
A=10
B=5
C=A+B
print("The sum of A and B is: ",C)
D=A-B
print("The difference of A and B is: ",D)
E=A*B
print("The product of A and B is: ",E)
F=A/B
print("The quotient of A and B is: ",F)
g=A%B
print("The remainder of A divided by B is: ",g)