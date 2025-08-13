import streamcool as sc

first_number = sc.slider("Enter the first number", 0, 10, 5, "first_number")
second_number = sc.slider("Enter the second number", 0, 10, 5, "second_number")
# third_number = sc.slider("Enter the third number", 0, 10, 9, "third_number")
sc.write(f"The sum of {first_number} and {second_number} is {first_number + second_number}", "result")
if sc.button("Just pressed"):
    print(f'{sc.button("Just pressed")=}')
    sc.write("The button was pressed")
    sc.write("The button was pressed2")
else:
    print(f'{sc.button("Just pressed")=}')
    sc.write("The button was not pressed")
    sc.write("The button was pressed2")
    sc.write("The button was pressed")
