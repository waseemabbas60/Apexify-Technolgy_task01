import smtplib
your_email = "Your Email"  # enter your gmail address here
your_password = "your Password"  # enter your gmail app password here
# list of people we want to send email to
pre_defined_mails = ["khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com","khosow642@gmail.com"]
# connect to gmail server on port 587
connection = smtplib.SMTP("smtp.gmail.com", 587)
# secure the connection
connection.starttls()
# log in to your gmail account
connection.login(user=your_email, password=your_password)
# send the same email to everyone in the list one by one
for i in range(0, len(pre_defined_mails)):
    connection.sendmail(
        from_addr=your_email,
        to_addrs=pre_defined_mails[i],
        msg="Subject:Test Mail\n\nHello"
    )
# all done, close the connection
connection.close() 