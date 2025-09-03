import os 
os.system("cls")

print(3+3)
print(3-3)
print(3*3)
print(30/10)
print(3**3) #det blir 3 upphöjt i 3
print(10%4) #10 modulus 4 
print(10//3) #10 delat på 3 utan decimaler

firstname=input("Skriv ditt förnamn här:")
lastname=input("Skriv ditt efternamn här:")
age =input("Skriv din ålder här:")
print("Välkommen", firstname,lastname, age,"år gammal!")

tal1=float (input("För att multiplicera två tal, skriv ditt första tal här:"))
tal2=float (input("Skriv ditt andra tal här:"))

produkt = tal1 * tal2

print("Produkten av", tal1, "gånger", tal2, "=", produkt)

#En BMI-kalkylator fungerar genom att ta din vikt i kilogram och dela den med din längd i meter upphöjt till två (vikt / (längd x längd))
vikt=float(input("För att veta din BMI, skriv först din vikt i Kg här:"))
langd=float(input("Skriv din längd i meter, (exempel: 1.80) här:"))

bmi=vikt/(langd*langd)

print("Din BMI är", bmi, "!")

age2=float(input("För att se hur många veckor gammal du är, skriv din ålder här:"))

veckor=age2*52 

print("Du är över", veckor, "veckor gammal")

#Kg * 2,20462 = lbs 
vikt2=float(input("För att se hur mycket du väger i pounds, skriv in din vikt i Kg här:"))
viktilbs=vikt2*2.20462
print("Din vikt i pounds är:", viktilbs)