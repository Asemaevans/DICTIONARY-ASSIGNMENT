import streamlit as st

st.set_page_config(page_title="LANGUAGE GROUP WK")

st.title("Word Dictionary")
st.subheader("Please pick a  language")


japanese_dictionary = {
    "hello": "konnichiwa",
    "thank you": "arigatou",
    "goodbye": "sayounara",
    "good morning": "ohayou",
    "good evening": "konbanwa",
    "excuse me": "sumimasen",
    "yes": "hai",
    "no": "iie",
    "love": "ai",
    "friend": "tomodachi",
    "family": "kazoku",
    "food": "tabemono",
    "drink": "nomimono",
    "school": "gakkou",
    "teacher": "sensei",
    "student": "gakusei",
    "time": "jikan",
    "japan": "nihon",
    "cat": "neko",
    "dog": "inu",
}

hausa_dictionary = {
    "house": "gida",
    "car": "mota",
    "hospital": "asibiti",
    "boy": "yaro",
    "girl": "yarinya",
    "tomorrow": "gobe",
    "school": "makaranta",
    "chicken": "kaza",
    "hand": "ido",
    "wash": "wanke",
    "elephant": "giwa",
    "yam": "doya",
    "potato": "dankali",
    "chair": "kujera",
    "donkey": "jaki",
    "horse": "doki",
    "money": "kudi",
    "mosque": "masallaci",
    "shoe": "takalmi",
    "twenty": "ashirin"
}

zulu_dictionary = {
    "sawubona": "Hello",
    "ngiyabonga": "Thank you",
    "hamba kahle": "Goodbye",
    "kusasa": "Tomorrow",
    "umndeni": "Family",
    "umngane": "Friend",
    "uthando": "Love",
    "amanzi": "Water",
    "ukudla": "Food",
    "isikhathi": "Time",
    "isikhumbuzo": "Memory",
    "umsebenzi": "Work",
    "umfundi": "Student",
    "uthisha": "Teacher",
    "ikhaya": "Home",
    "umhlaba": "World",
    "isibhedlela": "Hospital",
    "imoto": "Car",
    "isikhwama": "Bag",
    "izicathulo": "Shoes"
}

german_dictionary = {
    "apfel": "apple",
    "baum": "tree",
    "haus": "house",
    "katze": "cat",
    "hund": "dog",
    "auto": "car",
    "stuhl": "chair",
    "tisch": "table",
    "buch": "book",
    "blume": "flower",
    "schule": "school",
    "lehrer": "teacher",
    "freund": "friend",
    "wasser": "water",
    "essen": "food",
    "hemd": "shirt",
    "hose": "pants",
    "tage": "days",
    "monat": "month",
    "jahre": "years",
}

igbo_dictionary = {
    "hello": "Ndewo",
    "goodbye": "Ka ọ dị",
    "thank you": "Daalụ",
    "please": "Biko",
    "yes": "Ee",
    "no": "Mba",
    "how are you?": "Kedu?",
    "i love you": "A hụrụ m gị n’anya",
    "friend": "Enyi",
    "family": "Ezinụlọ",
    "water": "Mmiri",
    "food": "Nri",
    "house": "Ụlọ",
    "book": "Akwụkwọ",
    "school": "Ụlọ akwụkwọ",
    "sun": "Anwụ",
    "moon": "Onwa",
    "star": "Kpakpando",
    "child": "Nwa",
    "man": "Nwoke",
}

language = st.selectbox(
    "Choose a language dictionary:",
    ["Japanese", "Hausa", "Zulu", "German", "Igbo"]
)

word = st.text_input("Enter a word").lower()

if st.button("CLICK "):
    if language == "Japanese":
        result = japanese_dictionary.get(word)
    elif language == "Hausa":
        result = hausa_dictionary.get(word)
    elif language == "Zulu":
        result = zulu_dictionary.get(word)
    elif language == "German":
        result = german_dictionary.get(word)
    else:
        result = igbo_dictionary.get(word)

    if result:
        st.success(f"Translation: **{result}**")
    else:
        st.error("Not Found")
