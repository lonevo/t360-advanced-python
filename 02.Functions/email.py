def send_email(subject, body, to, cc=None):
    if cc is None:
        print(f"Sending email to: {to}")
    else:
        print(f"Sending email to: {to} with CC: {cc}")

send_email("Meeting Reminder","Dont forget the metting at 10 am","example@example.com")
send_email("Meeting Reminder","Dont forget the metting at 10 am","example@example.com",cc="someone_else@example.com")