
# IGBO DICTIONARY


igbo_dictionary = {
    "Hello": {
        "meaning": "Ndewo",
        "pronunciation": "N-deh-woh",
        "example": "Ndewo, kedu ka ị mere? (Hello, how are you?)",
    },
    "How are you": {
        "meaning": "Kedu ka ị mere?",
        "pronunciation": "Keh-doo kah ee meh-reh",
        "example": "Kedu ka ị mere taa? (How are you today?)",
    },
    "Good morning": {
        "meaning": "Ụtụtụ ọma",
        "pronunciation": "Oo-too-too oh-mah",
        "example": "Ụtụtụ ọma, nna m. (Good morning, my father.)",
    },
    "Welcome": {
        "meaning": "Nnọọ",
        "pronunciation": "N-naw-aw",
        "example": "Nnọọ n'ụlọ anyị. (Welcome to our home.)",
    },
    "Goodbye": {
        "meaning": "Ka ọ dị",
        "pronunciation": "Kah aw dee",
        "example": "Ka ọ dị, hụ gị echi. (Goodbye, see you tomorrow.)",
    },
    "Thank you": {
        "meaning": "Daalụ",
        "pronunciation": "Dah-loo",
        "example": "Daalụ maka enyemaka gị. (Thank you for your help.)",
    },
    "Please": {
        "meaning": "Biko",
        "pronunciation": "Bee-koh",
        "example": "Biko, mechie ụzọ ahụ. (Please, close that door.)",
    },
    "Sorry": {
        "meaning": "Ndo",
        "pronunciation": "N-doh",
        "example": "Ndo, emeghị m ya n'amaghị ama. (Sorry, I did not do it intentionally.)",
    },
    "Yes": {
        "meaning": "Ee",
        "pronunciation": "Eh-eh",
        "example": "Ee, aghọtara m. (Yes, I understand.)",
    },
    "No": {
        "meaning": "Mba",
        "pronunciation": "M-bah",
        "example": "Mba, daalụ. (No, thank you.)",
    },
    "Water": {
        "meaning": "Mmiri",
        "pronunciation": "M-mee-ree",
        "example": "Mmiri dị m mkpa. (I need water.)",
    },
    "Food": {
        "meaning": "Nri",
        "pronunciation": "N-ree",
        "example": "Nri a na-atọ ụtọ. (This food is delicious.)",
    },
    "House": {
        "meaning": "Ụlọ",
        "pronunciation": "Oo-law",
        "example": "Ụlọ anyị dị mma. (Our house is good.)",
    },
    "Book": {
        "meaning": "Akwụkwọ",
        "pronunciation": "Ah-kwuh-kwaw",
        "example": "Ana m agụ akwụkwọ. (I am reading a book.)",
    },
    "Friend": {
        "meaning": "Enyi",
        "pronunciation": "Eh-nyee",
        "example": "Enyi m bịara. (My friend has arrived.)",
    },
    "Man": {
        "meaning": "Nwoke",
        "pronunciation": "Nwoh-keh",
        "example": "Nwoke ahụ bịara. (That man has arrived.)",
    },
    "Woman": {
        "meaning": "Nwaanyị",
        "pronunciation": "Nwah-nyih",
        "example": "Nwaanyị ahụ dị mma. (That woman is fine.)",
    },
    "Child": {
        "meaning": "Nwa",
        "pronunciation": "Nwah",
        "example": "Nwa ahụ na-agụ akwụkwọ. (The child is reading.)",
    },
    "One": {
        "meaning": "Otu",
        "pronunciation": "Oh-too",
        "example": "Otu onye bịara. (One person came.)",
    },
    "Two": {
        "meaning": "Abụọ",
        "pronunciation": "Ah-bwoh",
        "example": "Abụọ n'ime ha bịara. (Two of them came.)",
    },

    st.set_page_config(page_title="Igbo Dictionary", page_icon="📖")
st.title("📖 English to Igbo Dictionary")
st.write("Select an English word or phrase from the dropdown below to translate it.")

word_list = sorted(igbo_dictionary.keys())

selected_word = st.selectbox(
    label="Choose a word:",
    options=word_list
)


if selected_word:
    # Fetch the details for the chosen word
    word_details = igbo_dictionary[selected_word]

    st.divider()  # Adds a clean horizontal line
    
    st.subheader(f"Igbo Meaning: {word_details['meaning']}")
    st.write(f"**Pronunciation:** {word_details['pronunciation']}")
    st.info(f"**Example:** {word_details['example']}")
}


