import streamlit as st
import pandas as pd
import base64
from pathlib import Path
 
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()
 
try:
    bin_str = get_base64_of_bin_file(
        Path(__file__).with_name("fly.png")
    )
    background = f'url("data:image/png;base64,{bin_str}")'
 
except FileNotFoundError:
    background = "none"
    st.warning("Файл с фоновым изображением не найден. Проверь имя файла.")
 
st.html(f"""
<style>
.stApp {{
    background-image: {background};
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}
 
.st-key-booking {{
    background-color: #ffffff !important;
    padding: 40px !important;
    border-radius: 24px !important;
    box-shadow: 0px 12px 40px rgba(0,0,0,0.25) !important;
    max-width: 600px !important;
    margin: 40px auto !important;
    border: none !important;
}}
 
.st-key-booking p,
.st-key-booking label,
.st-key-booking h1,
.st-key-booking h2,
.st-key-booking h3 {{
    color: #111827 !important;
    font-weight: 500 !important;
}}
</style>
""")
 
with st.container(border=True, key="booking"):
 
    st.title("Мое путешествие")
 
    country = st.selectbox(
        "Куда ты хочешь полететь?",
        ["Франция", "Италия", "Турция", "Испания", "Греция"]
    )
 
    # Города для каждой страны
    cities = {
        "Франция": [
            [48.8566, 2.3522],  # Париж
        ],
 
        "Италия": [
            [41.8919, 12.5113],  # Рим
        ],
 
        "Турция": [
            [41.01, 28.96],  # Стамбул
        ],
 
        "Испания": [
            [40.4168, -3.7038],  # Мадрид
        ],
 
        "Греция": [
            [37.9838, 23.7275],  # Афины
        ]
    }
 
    map_data = pd.DataFrame(
        cities[country],
        columns=["lat", "lon"]
    )
 
    st.map(map_data)
 
    budget = st.slider(
        "Какой у тебя бюджет?",
        10000,
        500000,
        100000,
        5000
    )
 
    if budget < 100000:
        level = "Эконом"
 
    elif budget > 300000:
        level = "Люкс"
 
    else:
        level = "Комфорт"
 
    type_of_trip = st.selectbox(
        "Какой тип отдыха предпочитаешь?",
        ["🏖️ Море", "🏛️ История", "🍽️ Еда", "🌿 Природа"]
    )
 
    if st.button("Показать"):
 
        st.info(f"{country} | {type_of_trip} | {level}")
 
        if country == "Франция":
 
            if type_of_trip == "🍽️ Еда":
                st.success(
                    "🥐 Французская кухня: луковый суп, "
                    "утиная ножка конфи, киш Лорен, крем-брюле."
                )
 
            elif type_of_trip == "🏖️ Море":
                st.success(
                    "🌊 Морской отдых: Ницца, Канны, "
                    "Лазурный берег и Биарриц."
                )
 
            elif type_of_trip == "🏛️ История":
                st.success(
                    "🏰 Исторический отдых: замки Луары, "
                    "Мон-Сен-Мишель и музеи Парижа."
                )
 
            elif type_of_trip == "🌿 Природа":
                st.success(
                    "🌿 Природа: поход вокруг Монблана, "
                    "тропы Прованса и ущелье Вердон."
                )
 
        elif country == "Италия":
 
            if type_of_trip == "🍽️ Еда":
                st.success(
                    "🍕 Итальянская кухня: пицца, паста "
                    "карбонара, лазанья и джелато."
                )
 
            elif type_of_trip == "🏖️ Море":
                st.success(
                    "🌊 Морской отдых: Амальфитанское побережье, "
                    "Лигурия и пляжи Сардинии."
                )
 
            elif type_of_trip == "🏛️ История":
                st.success(
                    "🏛️ Исторический отдых: Рим, Колизей "
                    "и Флоренция."
                )
 
            elif type_of_trip == "🌿 Природа":
                st.success(
                    "🌿 Природа: Доломитовые Альпы, "
                    "озеро Комо и национальный парк Гран-Парадизо."
                )
 
        elif country == "Турция":
 
            if type_of_trip == "🍽️ Еда":
                st.success(
                    "🥙 Турецкая кухня: кебаб, мезе, пиде, "
                    "баклава и турецкий чай."
                )
 
            elif type_of_trip == "🏖️ Море":
                st.success(
                    "🌊 Морской отдых: Анталья, Бодрум "
                    "и Олюдениз возле Фетхие."
                )
 
            elif type_of_trip == "🏛️ История":
                st.success(
                    "🏛️ Исторический отдых: Стамбул, Эфес "
                    "и Памуккале."
                )
 
            elif type_of_trip == "🌿 Природа":
                st.success(
                    "🌿 Природа: долины Каппадокии, "
                    "Ликийская тропа и горы Тавр."
                )
 
        elif country == "Испания":
 
            if type_of_trip == "🍽️ Еда":
                st.success(
                    "🥘 Испанская кухня: паэлья, тапас, "
                    "хамон и чуррос с шоколадом."
                )
 
            elif type_of_trip == "🏖️ Море":
                st.success(
                    "🌊 Морской отдых: Коста-Брава, "
                    "Коста-дель-Соль и пляжи Майорки."
                )
 
            elif type_of_trip == "🏛️ История":
                st.success(
                    "🏛️ Исторический отдых: Мадрид, Барселона "
                    "и Альгамбра в Гранаде."
                )
 
            elif type_of_trip == "🌿 Природа":
                st.success(
                    "🌿 Природа: национальный парк Пикос-де-Эуропа, "
                    "вулкан Тейде и побережье Коста-Брава."
                )
 
        elif country == "Греция":
 
            if type_of_trip == "🍽️ Еда":
                st.success(
                    "🫒 Греческая кухня: мусака, сувлаки, "
                    "дзадзики и греческий салат."
                )
 
            elif type_of_trip == "🏖️ Море":
                st.success(
                    "🌊 Морской отдых: Санторини, Крит, "
                    "Родос и пляжи Закинфа."
                )
 
            elif type_of_trip == "🏛️ История":
                st.success(
                    "🏛️ Исторический отдых: Афинский Акрополь, "
                    "Дельфы и древняя Олимпия."
                )
 
            elif type_of_trip == "🌿 Природа":
                st.success(
                    "🌿 Природа: гора Олимп, "
                    "ущелье Самарья и скалы Метеоры."
                )
 
        st.subheader("🌟 Что дальше?")
 
        col1, col2 = st.columns(2)
 
        with col1:
            st.link_button(
                "🏨 Подобрать отель",
                "https://ostrovok.ru/hotel/",
                use_container_width=True
            )
 
        with col2:
            st.link_button(
                "✈️ Подобрать маршрут",
                "https://www.aviasales.ru/",
                use_container_width=True
            )