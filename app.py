import streamlit as st

# Задача 1: Заглавие на приложението
st.title("🎮 Моята колекция от игри")

# Начални данни с добавени Fortnite, GTA VI и Valorant, както и директни интернет линкове (URL) за снимките
games = [
    "Minecraft",
    "FIFA",
    "Fortnite",
    "The Sims 4",
    "GTA VI",
    "Valorant"
]

genres = [
    "Приключенска",
    "Спортна",
    "Екшън",
    "Симулация",
    "Екшън",
    "Екшън"
]

# Използваме URL адреси на снимки, за да работи директно в уеб/GitHub
images = [
    "https://tse4.mm.bing.net/th/id/OIF.qR1OPTa6ftvAtAaSUxv3HQ?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://tse2.mm.bing.net/th/id/OIP._sNaKU8HyHsdmZO7YRGgHQHaEK?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://footballbrosio.io/data/image/game/Fortnite.png",
    "https://th.bing.com/th?id=OIF.vd6IUio%2fJOGqSi1DqRswNw&r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://tse1.mm.bing.net/th/id/OIF.Wr10ZiLYB641JZcYU4IwWg?r=0&rs=1&pid=ImgDetMain&o=7&rm=3",
    "https://th.bing.com/th?id=OIF.S7vDAuIWFscWs%2f%2bzrLgXEw&r=0&rs=1&pid=ImgDetMain&o=7&rm=3"
]

st.divider()

# Задача 2: Извеждане на игрите една до друга в колони (например по 3 на ред)
st.header("Списък с всички игри:")

# Определяме колко колони да има на един ред
cols_per_row = 3

for i in range(0, len(games), cols_per_row):
    # Създаваме колони за текущия ред
    cols = st.columns(cols_per_row)
    
    for j in range(cols_per_row):
        index = i + j
        if index < len(games):
            with cols[j]:
                st.subheader(games[index])
                st.write("Жанр:", genres[index])
                st.image(images[index], width=200) # Намалихме размера малко, за да се побират добре
                st.divider()

# Задача 3: Поле за въвеждане на име на игра и бутон „Провери“
st.header("Търсене на игра в колекцията")
user_game = st.text_input("Въведете име на игра:")

if st.button("Провери"):
    # Проверяваме дали въведената игра съществува в масива (без значение от малки/главни букви)
    found = False
    for g in games:
        if g.lower() == user_game.strip().lower():
            found = True
            break
            
    if found:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

st.divider()

# Задача 4: Падащо меню за избор на жанр и конструкции if-elif-else
st.header("Филтър по жанр")
selected_genre = st.selectbox(
    "Изберете жанр:", 
    ["Приключенска", "Спортна", "Екшън", "Симулация"]
)

if selected_genre == "Приключенска":
    st.info("Обичате приключения!")
elif selected_genre == "Спортна":
    st.info("Обичате спортни игри!")
elif selected_genre == "Екшън":
    st.info("Обичате динамични игри!")
elif selected_genre == "Симулация":
    st.info("Обичате игри, в които създавате свой свят!")

st.divider()

# Задача 5: Извеждане на броя на игрите в колекцията
total_games = len(games)
st.write(f"📊 **Общ брой игри в колекцията:** {total_games}")
