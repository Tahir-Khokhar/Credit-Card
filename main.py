sum_odd_digit = 0
sum_even_digit = 0
total = 0

card_number = input(f"Enter your credit card number : ")
card_number = card_number.replace("-" , "")
card_number = card_number.replace(" " , "")
card_number = card_number[::-1]
print(card_number)

for i in card_number[::2]:
    sum_odd_digit += int(i)
    
for i in card_number[::2]:
    i = int(i) * 2
    if (i >= 10):
        sum_even_digit += (1+ (i % 10))
    else:
        sum_even_digit += i
        
total = sum_odd_digit + sum_even_digit 

if (total % 10 == 0):
    print("Valide")
else:
    print("Invalide")