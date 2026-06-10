import streamlit as st

#Streamlit Calculator App

st.title("Basic Calculator")
st.write("Welceome to our ap please enter two values")

num1 = st.number_input(
    label="Enter num1 here",
    value=0.0,
    min_value = 0.0,
    max_value = 100000000.0,
    step=0.01,
    key="num1_input"
)

num2 = st.number_input(
    label="Enter num2 here",
    value=0.0,
    min_value = 0.0,
    max_value = 100000000.0,
    step=0.01,
    key="num2_input"
)

operators = []

if num2 == 0:
    operators = {'add', 'substract', 'multiply'}
else:
    operators = {'add', 'substract', 'multiply', 'divide'}


operator_choice = st.selectbox(
    label = "Choose an operation", 
    options=operators,
    key="operator_choice"
)

calculate_button = st.button(
    label="Calculate",
    key="calculate_button"
)

result=0
if calculate_button:
    # When the button is clicked
    if operator_choice=='add':
        result=num1+num2
    elif operator_choice=='substract':
        result=num1-num2
    elif operator_choice=='divide':
        result=num1/num2
    elif operator_choice=='multiply':
        result=num1*num2


    operator_dict = {
        'add' : '+',
        'substract' : '-',
        'divide' : '/',
        'multiply' : '*'
    }
    st.write(f"{num1} {operator_dict[operator_choice]} {num2} = {result}")
