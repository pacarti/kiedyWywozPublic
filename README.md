# kiedyWywozPublic
Uses ntfy.sh to send the notifications 2 days before given type of trash is being collected. Works with czystyregion.pl

## Functionality
Uses bs4(beautiful soup) to scrap the schedules a given type of garbage collection in your area.


The types are:
* commingled waste
* plastic
* paper
* glass
* BIO


Then, when the time comes - when in the next 2 or 1 day the given waste will be collected, it creates requests.post() to your notification channel created on ntfy.sh in order to send you the notification which can be then received on your smartphone with the ntfy.sh app, or web browser.

## How to use

Replace 'https://www.czystyregion.pl/Harmonogramy/<yourAreaCode>' at 6th line with your actual area schedule and 'https://ntfy.sh/<yourNotificationChannel>' with your notification channel created in ntfy.sh.

Then


```python3 kiedyWywozPublic.py```




You can also add it to your autostart apps so it launches on your PC boot.
