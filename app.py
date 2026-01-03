import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
EMAIL_HOST=os.getenv("EMAIL_HOST")
EMAIL_PORT=int(os.getenv("EMAIL_PORT"))
EMAIL_USER=os.getenv("EMAIL_USER")
EMAIL_PASSWORD=os.getenv("EMAIL_PASSWORD")
recipients=[
    "yy016403@gmail.com",
   # "chandrasrilekhaoffical@gmail.com",
   # "rjoshna9081@gmail.com",
   # "vprasannachakali92@gmail.com",
    #"pujithagummani@gmail.com",
]
message="""Subject:python developer Notification

Hello,


please do not reply to this email.

Regards,
yamuna
yamunapikkili11@gmail.com
9391132156
"""
#connect to SMTP server using host,port 
server=smtplib.SMTP(EMAIL_HOST, EMAIL_PORT)
server.starttls()
server.login(EMAIL_USER, EMAIL_PASSWORD)
for receiver in recipients:
    server.sendmail(
        EMAIL_USER,
        receiver,
        message
    )
    print(f"Email sent successfully to {receiver}")
server.quit()