import streamlit as st
import pandas as pd
import sqlite3
from database import setup_database, add_event, get_all_events

# Setup database on app start
setup_database()

st.title("Student Athlete Scheduler MVP")

# Form to add event
with st.form(key="add_event_form"):
    name = st.text_input("Event Name")
    start_time = st.text_input("Start Time (YYYY-MM-DD HH:MM)")
    end_time = st.text_input("End Time (YYYY-MM-DD HH:MM)")
    event_type = st.selectbox("Event Type", ["Class", "Practice", "Game", "Other"])
    submit = st.form_submit_button(label="Add Event")
    
    if submit:
        try:
            add_event(name, start_time, end_time, event_type)
            st.success("Event added successfully!")
        except ValueError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"Error: {e}")

# Display all events
st.subheader("All Scheduled Events")
events = get_all_events()
if events:
    df = pd.DataFrame(events, columns=["ID", "Name", "Start Time", "End Time", "Type"])
    st.dataframe(df)
else:
    st.info("No events scheduled. Add one above!")
    