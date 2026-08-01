import streamlit as st
import google.genai as genai

client=genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("AI Astrology Reader")
st.markdown(""" WELCOME !
Fill your birth details below and click **Generate My Astrology Report** to receive your personally tailored AI astro reading""")

def zodiac(dob):
    month=dob.month
    day=dob.day
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"

    else:
        return "Pisces"


  
    
name=st.text_input(" enter your name : ")
dob=st.date_input(" enter your date of birth with: ")
time_of_birth=st.time_input("enter the time of your birth : ")
AM_PM=st.selectbox("pick one :",["AM","PM"])
st.write(f"you choose : {AM_PM}")
place_of_birth=st.text_input(" enter your birth city & country :")
sign=zodiac(dob)
st.write(f" Your Zodian Sign : {sign}")  
prompt=f"""you are an expert astrologer. give me a detailed astrology report for the year 2026 for a person whose name is  {name} , whose date of birth,place of birth and time of birth is {dob} ,{place_of_birth},{time_of_birth} respectively. also consider whether that person is born in day or night which is present in {AM_PM}  and give me the reading within 800 words. include the following heading.
{name} you are born on {dob} in {place_of_birth} at {time_of_birth}. 
provide me the below mentioned details of the person in the report according to their {sign}-
1.personality traits
2.career 
3.love and relationships ( mention how they behave in love, what they can do for the person they love and what they expect from their loved ones)
4.marriage
5.wealth
6.health
7.today's horoscope
8.weekly horoscope
9.monthly horoscope
10.yearly horoscope
11.lucky number
12.lucky colour
13.lucky day of week
14.lucky gemstone
at the end write :
"This astrology report is AI-generated and meant for entertainment purpose only."""


if st.button("Generate my Astrology Report"):
    if (name=="") or( place_of_birth==""):
        st.warning("Please fill all the details")
    else:
        with st.spinner("Generating your astrology report........."):
            response=client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt
)
            st.write(response.text)
