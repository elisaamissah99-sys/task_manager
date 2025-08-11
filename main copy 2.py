#ask user to input their purchase amount as float
purchase_price =  float(input("enter purchase\n"))

#if the purchase is 100 cedis or more apply 20% discount and print amount to pay
if purchase_price >= 100:
    discount = 0.2*purchase_price
    price_to_pay = purchase_price - discount
    print(f"Kindly pay: {price_to_pay}")

#if the purchase is 50 cedis pr more apply 10% discount and print amount to pay
elif purchase_price >= 50:
    discount = 0.1*purchase_price
    price_to_pay = purchase_price - discount
    print(f"Kindly pay: {price_to_pay}")

# if the purchase is less than 50 cedis apply no discount and print amount to pay
else:
    print(f"Kindly pay:{purchase_price}")




