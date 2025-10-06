import pandas as pd
import re

def preprocess(chat_text):
    # 1️⃣ Regex to match WhatsApp date format (e.g., "01/09/2024, 8:56 pm -")
    re_for_date = r"\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{1,2}\s?[ap]m\s-\s"

    # 2️⃣ Split messages and extract date-times
    Messages = re.split(re_for_date, chat_text)
    dates_times = re.findall(re_for_date, chat_text)

    # 3️⃣ Remove first empty message if present
    if Messages and Messages[0].strip() == "":
        Messages = Messages[1:]

    # 4️⃣ Ensure both lists are same length (truncate to smallest length)
    min_len = min(len(Messages), len(dates_times))
    Messages = Messages[:min_len]
    dates_times = dates_times[:min_len]

    # 5️⃣ Create DataFrame
    dataset = pd.DataFrame({'Message': Messages, 'Date': dates_times})

    # 6️⃣ Extract sender name and clean messages
    re_for_Sender_Name = r'([\w\W]+?):\s'
    users = []
    msgs = []
    for m in dataset['Message']:
        entry = re.split(re_for_Sender_Name, m)
        if len(entry) >= 3:  # If username exists
            users.append(entry[1])
            msgs.append(entry[2])
        else:  # System message or group notification
            users.append('group_notification')
            msgs.append(entry[0])

    dataset['User'] = users
    dataset['Message'] = msgs

    # 7️⃣ Clean and convert date column
    dataset['Date'] = dataset['Date'].str.replace("\u202f", " ", regex=False)  # fix narrow no-break space
    dataset['Date'] = dataset['Date'].str.replace(" -", "", regex=False)       # remove dash
    dataset['Date'] = dataset['Date'].str.strip()                              # strip spaces
    dataset['Date'] = pd.to_datetime(dataset['Date'], format="%d/%m/%Y, %I:%M %p")
    dataset['Month_name'] = dataset['Date'].dt.strftime('%B')

    # 8️⃣ Extract datetime parts
    dataset['Year'] = dataset['Date'].dt.year
    dataset['Month'] = dataset['Date'].dt.month
    dataset['Day'] = dataset['Date'].dt.day
    dataset['Hour'] = dataset['Date'].dt.hour

    return dataset
