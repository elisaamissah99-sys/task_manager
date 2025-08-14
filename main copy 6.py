#open the fil email.txt in READ mode
#read and split the data using \n to get a list
file = open("email.txt", "r")
email = file.read().split("\n")
for emails in email:
    username = emails.split("@")[0]
    print(f"{email}, username: {username}")                       


    #open the fil email.txt in READ mode
file = open("email.txt", "r")

#read and split the data using \n to get a list
email = file.read().split("\n")

#loopover the list of emails and print a generated username for each of them i.e. username is all characters before @
for emails in email:
    username = emails.split("@") [0]
    print(username)