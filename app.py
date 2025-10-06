import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import urlextract # for extracting urls
import Helper
from preprocessing import preprocess
st.sidebar.title("Whatsapp Chat Analyzer")
file_Uploaded = st.sidebar.file_uploader("Upload Your Text File Here")

dataset = None # Initialize dataset variable
if file_Uploaded:
    bytes_data = file_Uploaded.getvalue()
    string_data = bytes_data.decode('utf-8')

    dataset = preprocess(string_data)
    st.dataframe(dataset) # Visualizing the preprocessed data

    user_list = dataset['User'].unique().tolist()

    user_list.remove('group_notification')  # Remove system messages from the list
    user_list.sort() # sort the user list alphabetically
    
    user_list.insert(0, 'Overall') # Add 'Overall' as the first option

    selected_user = st.sidebar.selectbox("Select User", user_list)

    show_Analysis = st.sidebar.button("Show Analysis")

    st.sidebar.button("Download Data")

    st.sidebar.button("About")

    st.sidebar.button("Contact Us")
    
    col1, col2, col3, col4 = st.columns(4)
    if show_Analysis:
        
        total_messages, total_words, total_media, total_links = Helper.fetch_stats(dataset, selected_user)

        with col1:
            st.text("Total Messages")
            st.text(total_messages)

        with col2:
            st.text("Total Words")
            st.text(total_words)
        
        with col3:
            st.text("Total Media")
            st.text(total_media)
        
        with col4:
            st.text("Total Links")
            st.text(total_links)

        col11, col12, col13, col14 = st.columns(4)
        
        

        
        # Representing the top 5 busiest person(batoooni)
        if selected_user == 'Overall':
            maxUser, maxMessages, minUser, minMessages = Helper.MinMax(dataset)

            with col11:
                st.text("Maximum No. of Messages Sent By User")
                st.text(maxUser)
            with col12:
                st.text("Maximum No: of Messages")
                st.text(maxMessages)
            with col13:
                st.text("Minimum No. of Messages Sent By User")
                st.text(minUser)
            with col14:
                st.text("Minimum No: of Messages")
                st.text(minMessages)


            

        col111, col112 = st.columns(2)
        usersCounts = dataset['User'].value_counts() # dataset['User'].value_counts() by default descending order me sort karta hai,
        with col111:
            st.title("Top 5 Busiest Members") 
            top5 = usersCounts.head(5)       
            st.bar_chart(top5, color="#FF0000") # usersCounts is the pandas series and bar_chart() fun can work easily on pandas series
        
        with col112:
            st.title("Top 10 Busiest Members")
            # We are gonna show the pie chart of each users contribution in the chat
            fig, ax = plt.subplots()
            top10 = usersCounts.head(10)
            ax.pie(top10, labels=top10.index, autopct='%1.1f%%')
            st.pyplot(fig)

        # Now we are gonna creating the word cloud


        myWordCloud = Helper.createWordCloud(selected_user, dataset)
        st.title("Word Cloud Of Chat")
        fig, ax = plt.subplots()
        ax.imshow(myWordCloud)
        st.pyplot(fig)

        emoji = Helper.analyzingEmojies(dataset)
        st.title("Emojies Analysis")
        st.write(emoji)
        

        st.title("The Timeline Of Messaging")
        timelineDf = Helper.timeline(dataset)
        timelineDf = timelineDf.set_index('Time')
        st.bar_chart(timelineDf[['Message']])  # safer in case of extra columns


