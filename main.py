# To run and test the code you need to update 4 places:
# 1. Change MY_EMAIL/MY_PASSWORD to your own details.
# 2. Go to your email provider and make it allow less secure apps.
# 3. Update the SMTP ADDRESS to match your email provider.
# 4. Update birthdays.csv to contain today's month and day.
# See the solution video in the 100 Days of Python Course for explainations.


import pandas
import random
import datetime as dt
import smtplib
# 1. Update the birthdays.csv
data=pandas.read_csv("birthdays.csv")
rows = data.to_dict(orient="records")
print(rows)

letters = ["letter_1", "letter_2", "letter_3"]



# 2. Check if today matches a birthday in the birthdays.csv
now = dt.datetime.now()
short_time = now.strftime("%m-%d")
birthdate = f"{int(rows[0]['month'])}-{int(rows[0]['day'])}"




# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
if "1961-12-21" == birthdate:
    letter = random.choice(letters)

    with open(f"./letter_templates/{letter}.txt", "r") as infile:
        data_l = infile.read()
    print(rows[0]['name'])
    updated_content = data_l.replace("[NAME]", rows[0]['name'])
    print(updated_content)
    # with open(f"{rows[0]['name']}.txt", "w") as outfile:
    #     outfile.write(updated_content)

# 4. Send the letter generated in step 3 to that person's email address.
    e_mail = "mirac.kavakli3@gmail.com"
    password ="rsxm ocoo wnjb qbmc"
    message = f"Subject: Happy Birthday!\n\n{updated_content}"
    to = rows[0]['email']
    connection = smtplib.SMTP("smtp.gmail.com")
    connection.starttls()
    connection.login(user=e_mail, password=password)
    connection.sendmail(from_addr=e_mail, to_addrs="miracinyenisi@gmail.com", msg=message)


