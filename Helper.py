from wordcloud import WordCloud
import wordcloud
import urlextract
import emoji
import pandas as pd 
from collections import Counter
def fetch_stats(df, user):
    

    if user == 'Overall':
        total_messages = df['Message'].shape[0]
        total_words = df['Message'].apply(lambda x: len(x.split())).sum()
        total_media = df['Message'].apply(lambda x:1 if x=='<Media omitted>\n' else 0).sum()
        extractor = urlextract.URLExtract()
        total_links = df['Message'].apply(lambda x: len(extractor.find_urls(x))).sum()
    if user != 'Overall':
        new_df = df[df['User'] == user]
        total_messages = new_df['Message'].shape[0]
        total_words = new_df['Message'].apply(lambda x: len(x.split())).sum()
        total_media = new_df['Message'].apply(lambda x: 1 if x=='<Media omitted>\n' else 0).sum()
        extractor = urlextract.URLExtract()
        total_links = new_df['Message'].apply(lambda x: len(extractor.find_urls(x))).sum()
    
    return total_messages, total_words, total_media, total_links


def MinMax(df):
    user_message_counts = df['User'].value_counts()
    
    maxMessages = user_message_counts.max()
    minMessages = user_message_counts.min()
    
    maxUser = user_message_counts.idxmax()
    minUser = user_message_counts.idxmin()
    
    return maxUser, maxMessages, minUser, minMessages


def createWordCloud(selected_User, df):
    wc = WordCloud(width = 500, height = 500, min_font_size = 10, background_color = 'white')
    userDF = df[df['User'] == selected_User]
    df_wc = wc.generate(df['Message'].str.cat(sep = " "))
    return df_wc

def analyzingEmojies(df):
    emojies = []
    for message in df['Message']:
        emojies.extend([c for c in message if emoji.is_emoji(c)])
    
    # Count each emoji
    emoji_counts = pd.Series(Counter(emojies)).sort_values(ascending=False)
    return emoji_counts



def timeline(df):
    # Step 1: Group the data by Month and Year
    timelineDf = df.groupby(['Year', 'Month']).count()['Message'].reset_index()

    # Step 2: Create a "Time" column combining Month name and Year
    timelineDf['Time'] = timelineDf['Month'].astype(str) + "-" + timelineDf['Year'].astype(str)
    timelineDf = df.groupby(['Month_name', 'Year']).count()['Message'].reset_index()
    timelineDf['Time'] = timelineDf['Month_name'] + "-" + timelineDf['Year'].astype(str)

    return timelineDf

