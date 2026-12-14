count = 0

def password_check(action="None", login_password="None",
                   download_password="None", view_password="None"):

    global count

    if count >= 3:
        print("Today's limit is over, continue tomorrow.")
        return

    if action == "login":
        if login_password == "prithivi2004":
            print("Login Successful")
        else:
            print("Login Failed")
            count += 1
            print("Attempts left:", 3 - count)

    elif action == "download":
        if download_password == "2004":
            print("Download Successful")
        else:
            print("Download Failed")
            count += 1
            print("Attempts left:", 3 - count)

    elif action == "view":
        if view_password == "123456":
            print("View Successful")
        else:
            print("View Failed")
            count += 1
            print("Attempts left:", 3 - count)

    else:
        print("Invalid Action")

    if count == 3:
        print("Today's limit is over, continue tomorrow.")


# Function calls
password_check("login", login_password="prithivi204")
password_check("download", download_password="123")
password_check("view", view_password="111")


