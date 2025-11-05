import streamlit as st
from html_parser import fetch_rates_html

def convert_currency(amount, from_currency, to_currency, rates):
    if from_currency not in rates or to_currency not in rates:
        return None
    amount_in_rub = amount * rates[from_currency]
    result = amount_in_rub / rates[to_currency]
    return round(result, 4)

def main():
    st.title("Конвертер валют по курсам ЦБ РФ (HTML)")

    try:
        rates = fetch_rates_html()
    except RuntimeError as e:
        st.error(str(e))
        return

    currencies = list(rates.keys())
    from_currency = st.selectbox("Исходная валюта", currencies, index=currencies.index('USD'))
    to_currency = st.selectbox("Целевая валюта", currencies, index=currencies.index('RUB'))

    amount = st.number_input("Сумма", min_value=0.0, step=0.01)

    if st.button("Конвертировать"):
        if amount > 0:
            result = convert_currency(amount, from_currency, to_currency, rates)
            if result is None:
                st.error("Выбраны некорректные валюты")
            else:
                st.success(f"{amount} {from_currency} = {result} {to_currency}")
        else:
            st.error("Введите сумму больше нуля")

if __name__ == "__main__":
    main()
