import streamlit as st
import streamlit.components.v1 as components
import json

from modules.map_engine import create_india_map
from streamlit_folium import st_folium
from shapely.geometry import shape,Point

st.set_page_config(
    page_title="Indian Culture Explorer",
    page_icon="indian_flag.png",
    layout="wide"
)

st.title("Indian Culture Explorer")
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        120deg,
        #FFE0B2 0%,
        #FFFFFF 50%,
        #C8E6C9 100%
    );
}

h1 {
    color: #D35400;
    text-align: center;
    font-weight: 800;
}

h2, h3 {
    color: #138808;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #ff9933,
        #ffffff,
        #138808
    );
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Explore",
    [
        "Home",
        "Explore India",
        "Festivals",
        "Cultural Explorer",
        "Heritage",
        "State Comparison",
        "Cultural Quiz",
        "Research Analytics"
    ]
)

if page == "Home":
    st.subheader("Discover the cultural diversity of India!")

elif page == "Explore India":
    st.subheader("Explore India's States")

elif page == "Cultural Explorer":

    st.title("🎭 Indian Cultural Explorer")

    st.caption(
        "Discover the diverse cultural traditions of India "
        "across its 28 States and 8 Union Territories."
    )

    # Load cultural databases
    with open("data/state_data.json", encoding="utf-8") as file:
        state_data = json.load(file)

    with open("data/ut_data.json", encoding="utf-8") as file:
        ut_data = json.load(file)

    culture_data = {**state_data, **ut_data}

    # Region selection
    selected_region = st.selectbox(
        "Choose a State or Union Territory",
        sorted(culture_data.keys())
    )

    # Display selected region information
    region_info = culture_data[selected_region]

    st.header(f"🌏 Culture of {selected_region}")

    st.write("**Capital:**", region_info["capital"])

    st.divider()

    # Traditional Art
    with st.expander("🎨 Traditional Art", expanded=True):
        for art in region_info["traditional_art"]:
            st.write("•", art)

    # Folk Dances
    with st.expander("💃 Folk Dances"):
        for dance in region_info["folk_dances"]:
            st.write("•", dance)

    # Music
    with st.expander("🎵 Music"):
        for music in region_info["music"]:
            st.write("•", music)

    # Festivals
    with st.expander("🎉 Festivals"):
        for festival in region_info["festivals"]:
            st.write("•", festival)

    # Traditional Cuisine
    with st.expander("🍛 Traditional Cuisine"):
        for food in region_info["cuisine"]:
            st.write("•", food)

    # Historical Heritage
    with st.expander("🏛️ Historical Heritage"):
        for place in region_info["heritage"]:
            st.write("•", place)
    st.subheader("Explore Indian Culture")

elif page == "Festivals":
    st.title("🎉 Indian Festival Explorer")

    st.caption(
        "Explore India's vibrant festivals, traditions "
        "and cultural celebrations across all 36 regions."
    )

    with open("data/state_data.json", encoding="utf-8") as file:
        state_data = json.load(file)

    with open("data/ut_data.json", encoding="utf-8") as file:
        ut_data = json.load(file)

    culture_data = {**state_data, **ut_data}
    festival_list = []

    for region, info in culture_data.items():
        for festival in info["festivals"]:
            festival_list.append({
                "festival": festival,
                "region": region
            })

    st.subheader("📊 Festival Statistics")

    total_festivals = len(festival_list)
    total_regions = len(culture_data)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Festival Entries", total_festivals)

    with col2:
        st.metric("Regions Covered", total_regions)
    
    st.subheader("📊 Festival Statistics")

    total_festivals = len(festival_list)
    total_regions = len(culture_data)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Festival Entries", total_festivals)

    with col2:
        st.metric("Regions Covered", total_regions) 

    st.subheader("🔍 Search Festivals")

    search_query = st.text_input(
        "Enter a festival name",
        placeholder="Example: Pongal, Diwali, Bihu..."
    )

    filtered_festivals = [
        item for item in festival_list
        if search_query.lower() in item["festival"].lower()
    ]  

    selected_region = st.selectbox(
        "Filter by State or Union Territory",
        ["All Regions"] + sorted(culture_data.keys())
    )

    if selected_region != "All Regions":
        filtered_festivals = [
            item for item in filtered_festivals
            if item["region"] == selected_region
        ]

    st.subheader("🎊 Festival Results")

    if filtered_festivals:

        for item in filtered_festivals:

            with st.container(border=True):

                st.markdown(
                    f"### 🎉 {item['festival']}"
                )

                st.write(
                    f"📍 Region: {item['region']}"
                )

    else:
        st.warning(
            "No festivals found. Try another festival name."
        ) 
   
    st.subheader("Indian Festivals")

elif page == "Heritage":
    st.title("🏛️ Indian Heritage Gallery")

    st.caption(
        "Explore India's magnificent monuments, "
        "historical places and architectural heritage."
    )

    with open("data/state_data.json", encoding="utf-8") as file:
        state_data = json.load(file)

    with open("data/ut_data.json", encoding="utf-8") as file:
        ut_data = json.load(file)

    culture_data = {**state_data, **ut_data}

    heritage_list = []

    for region, info in culture_data.items():
        for place in info["heritage"]:
            heritage_list.append({
                "place": place,
                "region": region
            })

    st.subheader("📊 Heritage Statistics")

    total_sites = len(heritage_list)
    total_regions = len(culture_data)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Heritage Entries", total_sites)

    with col2:
        st.metric("Regions Covered", total_regions)

    st.subheader("🔍 Search Heritage Sites")

    search_query = st.text_input(
        "Enter a monument or heritage site name",
        placeholder="Example: Taj Mahal, Hampi, Mahabalipuram..."
    )

    filtered_heritage = [
        item for item in heritage_list
        if search_query.lower() in item["place"].lower()
    ]

    selected_region = st.selectbox(
        "Filter by State or Union Territory",
        ["All Regions"] + sorted(culture_data.keys())
    )

    if selected_region != "All Regions":
        filtered_heritage = [
            item for item in filtered_heritage
            if item["region"] == selected_region
        ]

    st.subheader("🏛️ Heritage Sites")

    if filtered_heritage:

        for item in filtered_heritage:

            with st.container(border=True):

                st.markdown(
                    f"### 🏛️ {item['place']}"
                )

                st.write(
                    f"📍 Region: {item['region']}"
                )

    else:
        st.warning(
            "No heritage sites found. Try another name."
        )

    st.subheader("Indian Heritage")

elif page == "State Comparison":
    st.title("⚖️ Indian State Comparison")

    st.caption(
        "Compare the cultural traditions of "
        "two Indian States or Union Territories."
    )

    with open("data/state_data.json", encoding="utf-8") as file:
        state_data = json.load(file)

    with open("data/ut_data.json", encoding="utf-8") as file:
        ut_data = json.load(file)

    culture_data = {**state_data, **ut_data}

    st.subheader("🔍 Select Regions to Compare")

    regions = sorted(culture_data.keys())

    col1, col2 = st.columns(2)

    with col1:
        region1 = st.selectbox(
            "Choose First Region",
            regions,
            index=regions.index("Tamil Nadu")
        )

    with col2:
        region2 = st.selectbox(
            "Choose Second Region",
            regions,
            index=regions.index("Kerala")
        )

    st.divider()

    st.subheader("📊 Cultural Comparison")

    info1 = culture_data[region1]
    info2 = culture_data[region2]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"### 🇮🇳 {region1}")
        st.write("**Capital:**", info1["capital"])

    with col2:
        st.markdown(f"### 🇮🇳 {region2}")
        st.write("**Capital:**", info2["capital"])

    st.divider()

    st.subheader("🎨 Traditional Art Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for art in info1["traditional_art"]:
            st.write("•", art)

    with col2:
        st.markdown(f"**{region2}**")
        for art in info2["traditional_art"]:
            st.write("•", art)

    st.divider()

    st.subheader("💃 Folk Dance Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for dance in info1["folk_dances"]:
            st.write("•", dance)

    with col2:
        st.markdown(f"**{region2}**")
        for dance in info2["folk_dances"]:
            st.write("•", dance)

    st.divider()

    st.subheader("🎵 Music Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for music in info1["music"]:
            st.write("•", music)

    with col2:
        st.markdown(f"**{region2}**")
        for music in info2["music"]:
            st.write("•", music)

    st.divider()

    st.subheader("🎉 Festival Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for festival in info1["festivals"]:
            st.write("•", festival)

    with col2:
        st.markdown(f"**{region2}**")
        for festival in info2["festivals"]:
            st.write("•", festival)

    st.divider()

    st.subheader("🍛 Traditional Cuisine Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for food in info1["cuisine"]:
            st.write("•", food)

    with col2:
        st.markdown(f"**{region2}**")
        for food in info2["cuisine"]:
            st.write("•", food)

    st.divider()

    st.subheader("🏛️ Historical Heritage Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**{region1}**")
        for place in info1["heritage"]:
            st.write("•", place)

    with col2:
        st.markdown(f"**{region2}**")
        for place in info2["heritage"]:
            st.write("•", place)

    st.subheader("Compare Indian States")

elif page == "Cultural Quiz":
    st.title("🧠 Indian Culture Quiz")

    st.caption(
        "Test your knowledge of India's "
        "traditional arts, dances, music and festivals."
    )

    st.info(
        "Choose the correct answer for each question "
        "and test how well you know Indian culture!"
    )

    all_questions = [
        {
            "question": "Which festival is known as the Festival of Lights?",
            "options": ["Pongal", "Diwali", "Bihu", "Onam"],
            "answer": "Diwali"
        },
        {
            "question": "Bharatanatyam originated in which state?",
            "options": ["Kerala", "Punjab", "Tamil Nadu", "Assam"],
            "answer": "Tamil Nadu"
        },
        {
            "question": "Which state is famous for Bihu dance?",
            "options": ["Assam", "Gujarat", "Goa", "Bihar"],
            "answer": "Assam"
        },
        {
            "question": "Kathakali is associated with which state?",
            "options": ["Rajasthan", "Kerala", "Manipur", "Odisha"],
            "answer": "Kerala"
        },
        {
            "question": "Garba is traditionally associated with which state?",
            "options": ["Gujarat", "Maharashtra", "Sikkim", "Haryana"],
            "answer": "Gujarat"
        },
        {
            "question": "Which state celebrates the festival of Onam?",
            "options": ["Kerala", "Punjab", "Bihar", "Goa"],
            "answer": "Kerala"
        },
        {
            "question": "Which dance form is famous in Punjab?",
            "options": ["Bhangra", "Ghoomar", "Lavani", "Bihu"],
            "answer": "Bhangra"
        },
        {
            "question": "Which state is famous for the Hornbill Festival?",
            "options": ["Nagaland", "Assam", "Tripura", "Sikkim"],
            "answer": "Nagaland"
        },
        {
            "question": "Which painting style is associated with Bihar?",
            "options": ["Madhubani", "Warli", "Pattachitra", "Kalamkari"],
            "answer": "Madhubani"
        },
        {
            "question": "Which state is famous for the dance form Ghoomar?",
            "options": ["Rajasthan", "Kerala", "Tamil Nadu", "Manipur"],
            "answer": "Rajasthan"
        },
        {
            "question": "Pongal is primarily celebrated in which state?",
            "options": ["Tamil Nadu", "Punjab", "Goa", "Assam"],
            "answer": "Tamil Nadu"
        },
        {
            "question": "Which state is famous for Pattachitra paintings?",
            "options": ["Odisha", "Haryana", "Sikkim", "Mizoram"],
            "answer": "Odisha"
        },
        {
            "question": "Lavani is a traditional dance form of which state?",
            "options": ["Maharashtra", "Kerala", "Bihar", "Meghalaya"],
            "answer": "Maharashtra"
        },
        {
            "question": "Which festival is celebrated in Assam during spring?",
            "options": ["Bohag Bihu", "Onam", "Pongal", "Lohri"],
            "answer": "Bohag Bihu"
        },
        {
            "question": "Which state is famous for Yakshagana?",
            "options": ["Karnataka", "Punjab", "Nagaland", "Goa"],
            "answer": "Karnataka"
        }
    ]

    import random

    if "quiz_questions" not in st.session_state:
        st.session_state.quiz_questions = random.sample(
            all_questions, 5
        )

    quiz_questions = st.session_state.quiz_questions

    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    st.subheader("📝 Answer the Questions")

    user_answers = []

    for index, question in enumerate(quiz_questions):

        st.markdown(
            f"**Question {index + 1}: {question['question']}**"
        )

        selected_answer = st.radio(
            "Choose your answer:",
            question["options"],
            key=f"quiz_question_{index}"
        )

        user_answers.append(selected_answer)

        st.divider()

    if st.button("🚀 Submit Quiz"):

        score = 0

        for index, question in enumerate(quiz_questions):

            if user_answers[index] == question["answer"]:
                score += 1

        st.session_state.quiz_score = score
        st.session_state.quiz_submitted = True

    if st.session_state.quiz_submitted:

        st.divider()

        st.subheader("🏆 Quiz Results")

        score = st.session_state.quiz_score

        st.metric(
            "Your Score",
            f"{score} / {len(quiz_questions)}"
        )

        if score == 5:
            st.success("🌟 Perfect! Excellent cultural knowledge!")

        elif score >= 3:
            st.success("👏 Great work! You know Indian culture well.")

        else:
            st.info("📚 Keep learning! You can improve your score.")
    if st.button("🔄 Restart Quiz"):

            st.session_state.quiz_score = 0
            st.session_state.quiz_submitted = False

            for index in range(len(quiz_questions)):
                st.session_state.pop(
                    f"quiz_question_{index}", None
                )

            st.session_state.quiz_questions = random.sample(
                all_questions, 5
            )

            st.rerun()

    st.subheader("Indian Cultural Quiz")

elif page == "Research Analytics":
    st.title("📊 Indian Culture Research Analytics")

    st.caption(
        "Explore statistical insights into India's "
        "cultural diversity across 28 States and 8 Union Territories."
    )

    st.info(
        "Analyse traditional art, folk dances, music, "
        "festivals, cuisine and historical heritage."
    )

    with open("data/state_data.json", encoding="utf-8") as file:
        state_data = json.load(file)

    with open("data/ut_data.json", encoding="utf-8") as file:
        ut_data = json.load(file)

    culture_data = {**state_data, **ut_data}

    total_regions = len(culture_data)

    total_art = sum(
        len(info["traditional_art"])
        for info in culture_data.values()
    )

    total_dances = sum(
        len(info["folk_dances"])
        for info in culture_data.values()
    )

    total_music = sum(
        len(info["music"])
        for info in culture_data.values()
    )

    total_festivals = sum(
        len(info["festivals"])
        for info in culture_data.values()
    )

    total_cuisine = sum(
        len(info["cuisine"])
        for info in culture_data.values()
    )

    total_heritage = sum(
        len(info["heritage"])
        for info in culture_data.values()
    )

    total_entries = (
        total_art + total_dances + total_music
        + total_festivals + total_cuisine + total_heritage
    )

    st.subheader("📈 Cultural Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Regions", total_regions)

    with col2:
        st.metric("Total Cultural Entries", total_entries)

    with col3:
        st.metric("Traditional Art", total_art)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Folk Dances", total_dances)

    with col2:
        st.metric("Music Entries", total_music)

    with col3:
        st.metric("Festivals", total_festivals)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Cuisine Entries", total_cuisine)

    with col2:
        st.metric("Heritage Entries", total_heritage)

    with col3:
        st.metric("States + UTs", "28 + 8")

    st.divider()

    st.subheader("📊 Cultural Category Distribution")

    category_data = {
        "Traditional Art": total_art,
        "Folk Dances": total_dances,
        "Music": total_music,
        "Festivals": total_festivals,
        "Cuisine": total_cuisine,
        "Heritage": total_heritage
    }

    st.bar_chart(category_data)

    st.divider()

    st.subheader("🌏 Region-wise Cultural Entries")

    region_statistics = {}

    for region, info in culture_data.items():

        region_total = (
            len(info["traditional_art"])
            + len(info["folk_dances"])
            + len(info["music"])
            + len(info["festivals"])
            + len(info["cuisine"])
            + len(info["heritage"])
        )

        region_statistics[region] = region_total

    st.bar_chart(region_statistics)

    st.divider()

    st.subheader("🏆 Top 5 Regions by Cultural Entries")

    top_regions = dict(
        sorted(
            region_statistics.items(),
            key=lambda item: item[1],
            reverse=True
        )[:5]
    )

    st.bar_chart(top_regions)

    for rank, (region, count) in enumerate(
        top_regions.items(), start=1
    ):
        st.write(f"**{rank}. {region}** — {count} entries")

    st.subheader("Cultural Research Analytics ")
    
if page == "Home":
    st.success("🇮🇳 Welcome to India's Cultural Heritage!")

    st.markdown("""
    <div style="
        text-align:center;
        padding:25px;
        background:linear-gradient(120deg,#FF9933,#FFFFFF,#138808);
        border-radius:15px;
        margin-bottom:20px;
    ">
        <h1 style="color:#333333;">
            Discover Incredible India
        </h1>
        <p style="font-size:18px;color:#333333;">
            Explore the traditions, art, music and heritage
            of India's 36 regions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("States", "28", "India")

    with col2:
        st.metric("Union Territories", "8", "India")

    with col3:
        st.metric("Cultural Categories", "5", "Explore")

    with col4:
        st.metric("Regions", "36", "One Nation")

    st.markdown("---")

    st.header("🌏 Discover India's Cultural Diversity")

    st.write(
        """
        India is home to a remarkable variety of languages,
        traditions, art forms, music, dance, festivals and cuisines.

        Explore the different regions of India and discover
        the unique cultural identity of each state.
        """
    )

    st.markdown("## ✨ What Can You Explore?")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🎨 **Traditional Arts**\n\nDiscover India's beautiful paintings and crafts.")
        st.info("💃 **Folk Dances**\n\nExplore traditional dances from different regions.")
        st.info("🎵 **Music & Traditions**\n\nLearn about India's diverse musical heritage.")

    with col2:
        st.info("🎉 **Festivals**\n\nDiscover celebrations across India.")
        st.info("🍛 **Traditional Cuisine**\n\nExplore famous regional foods.")
        st.info("🏛️ **Heritage**\n\nDiscover India's historic places and monuments.")

    st.success(
        "Select a destination from the navigation menu "
        "to begin your cultural journey! 🇮🇳"
    )

    st.markdown("---")
    
if page == "Explore India":

    st.title("Explore India's Cultural Map")

    st.caption(
        "Discover the traditions, arts, festivals, "
        "music and heritage of all 28 States and 8 Union Territories."
    )   

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("States","28")

    with col2:
        st.metric("Union Territories","8")

    with col3:
        st.metric("Total Regions","36")

    st.info(
        "Click on any State or Union Territory "
        "on the map to explore it cultural heritage."
    )    
    #Create the interactive India map
    india_map = create_india_map()

    #Display the map in Streamlit
    map_data = st_folium(
        india_map,
        width=None,
        height=600,
        returned_objects=[
            "last_object_clicked",
            "last_object_clicked_popup"
       ]
    )

    #Detect the selected state
    if map_data and map_data.get("last_object_clicked"):
        
        clicked_lat = map_data["last_object_clicked"]["lat"]
        clicked_lon = map_data["last_object_clicked"]["lng"]
        
        with open(
            "data/india_states.geojson",
            encoding="utf-8"
        ) as file:
            india_data = json.load(file)

        clicked_point = Point(clicked_lon, clicked_lat)

        selected_state = None

        state_name_corrections = {

            "NCT of Delhi": "Delhi",
            "Jammu & Kashmir":"Jammu and Kashmir",
            "Andaman & Nicobar Island": "Andaman and Nicobar Islands",
            "Dadara & Nagar Havelli": "Dadra and Nagar Haveli and Daman and Diu",
            "Daman & Diu": "Dadra and Nagar Haveli and Daman and Diu"

        }
       
        for feature in india_data["features"]:
            state_geometry = shape(feature["geometry"])
           
            if state_geometry.covers(clicked_point):
                selected_state = feature["properties"]["ST_NM"]
                break
        selected_state = state_name_corrections.get(
            selected_state, selected_state
        )
    
        if selected_state:
            st.success(f"Selected Region: {selected_state}")

            # Load State database
            with open("data/state_data.json", encoding="utf-8") as file:
                state_data = json.load(file)

            # Load Union Territory database
            with open("data/ut_data.json", encoding="utf-8") as file:
                ut_data = json.load(file)

            # Combine both databases
            culture_data = {**state_data, **ut_data}

            if selected_state in culture_data:

                state_info = culture_data[selected_state]

                st.header(f"🌏 Culture of {selected_state}")

                st.subheader("🎨 Traditional Art")
                st.write(", ".join(state_info["traditional_art"]))

                st.subheader("💃 Folk Dances")
                st.write(", ".join(state_info["folk_dances"]))

                st.subheader("🎵 Music")
                st.write(", ".join(state_info["music"]))

                st.subheader("🎉 Festivals")
                st.write(", ".join(state_info["festivals"]))

                st.subheader("🍛 Traditional Cuisine")
                st.write(", ".join(state_info["cuisine"]))

                st.subheader("🏛️ Historical Heritage")
                st.write(", ".join(state_info["heritage"]))

            else:
                st.warning("Cultural information is not available for this region yet.")