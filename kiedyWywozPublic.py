from datetime import date, timedelta, datetime
from time import sleep
import requests, logging, os, json, bs4, re

def scrapDictsTable():
    address = 'https://www.czystyregion.pl/Harmonogramy/<yourAreaCode>'

    try:
        res = requests.get(address)
    except ConnectionError:
        print('Connection error!')
        exit()

    soup = bs4.BeautifulSoup(res.text, 'html.parser')

    scriptElem = soup.select('div.page-content > script')[1]

    script_text = scriptElem.string

    # Use regex to find the JSON.parse() content
    match = re.search(r'events:\s*JSON\.parse\(`(.+?)`\)', script_text, re.S)
    if match:
        json_str = match.group(1)
        dictsOdpady = json.loads(json_str) # parse to Python dict
        # print(dictsOdpady)
    else:
        print("Could not find events data!")



    # Save to a JSON file with indentation for readability:
    with open('dictsOdpady.json', 'w', encoding='utf-8') as f:
        json.dump(dictsOdpady, f, ensure_ascii=False, indent=4)


def blackTomorrow(odpadyZmieszane):
    # jesli jutro wywoz czarnego, prawda, inaczej falsz
    if str(tomorrow) in odpadyZmieszane:
        return True
    else:
        return False

def yellowTomorrow(dictPlastik):
    if str(tomorrow) in dictPlastik:
        return True
    else:
        return False

def blueTomorrow(dictPapier):
    if str(tomorrow) in dictPapier:
        return True
    else:
        return False

def greenTomorrow(dictSzklo):
    if str(tomorrow) in dictSzklo:
        return True
    else:
        return False

def brownTomorrow(dictBIO):
    if str(tomorrow) in dictBIO:
        return True
    else:
        return False

# ================ for the day after tomorrow ========================:
def blackDATomorrow(odpadyZmieszane):
    # jesli jutro wywoz czarnego, prawda, inaczej falsz
    if str(dayAfterTomorrow) in odpadyZmieszane:
        return True
    else:
        return False

def yellowDATomorrow(dictPlastik):
    if str(dayAfterTomorrow) in dictPlastik:
        return True
    else:
        return False

def blueDATomorrow(dictPapier):
    if str(dayAfterTomorrow) in dictPapier:
        return True
    else:
        return False

def greenDATomorrow(dictSzklo):
    if str(dayAfterTomorrow) in dictSzklo:
        return True
    else:
        return False

def brownDATomorrow(dictBIO):
    if str(dayAfterTomorrow) in dictBIO:
        return True
    else:
        return False

# if tomorrow is a new year, load a new dicts file

os.chdir(os.path.dirname(os.path.abspath(__file__)))

tomorrow = date.today() + timedelta(days = 1)
dayAfterTomorrow = date.today() + timedelta(days = 2)


# If the year in dictsOdpady differs than current year, load a new file

if os.path.exists('dictsOdpady.json'): 
    with open('dictsOdpady.json', 'r') as f:
        dictsOdpady = json.load(f)
else:
    scrapDictsTable()




with open('dictsOdpady.json', 'r') as f:
    dictsOdpady = json.load(f)

# convert this list of dictionaries into lists of each waste

dictOdpadyZmieszane = []
dictPlastik = []
dictPapier = []
dictSzklo = []
dictBIO = []



for dict in dictsOdpady:
    if dict["title"] == "Odpady zmieszane":
        # print(dict["start"])
        dictOdpadyZmieszane.append(dict["start"])
    if dict["title"] == "Tworzywa sztuczne/ Metale":
        dictPlastik.append(dict["start"])
    if dict["title"] == "Papier":
        dictPapier.append(dict["start"])
    if dict["title"] == "Szkło":
        dictSzklo.append(dict["start"])
    if dict["title"] == "Odpady BIO":
        dictBIO.append(dict["start"])



# Determine if today is the proper day to send the notification
# for each waste dict, send an push notification when it's going to be a litter collection



while True:
    try:
        if blackTomorrow(dictOdpadyZmieszane):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Jutro odbiór odpadów zmieszanych 🗑️ Wystaw czarny pojemnik! ⬛⬛⬛')
        if yellowTomorrow(dictPlastik):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Jutro odbiór plastiku/metalu. Wystaw żółty worek! 🟨🟨🟨')
        if blueTomorrow(dictPapier):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Jutro odbiór papieru. Wystaw niebieski worek! 🟦🟦🟦')
        if greenTomorrow(dictSzklo):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Jutro odbiór szkła. Wystaw zielony worek! 🟩🟩🟩')
        if brownTomorrow(dictBIO):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Jutro odbiór odpadów BIO 🗑️ Wystaw brązowy pojemnik! 🟫🟫🟫')

        # Notification for the day after tomorrow:
        if blackDATomorrow(dictOdpadyZmieszane):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Pojutrze odbiór odpadów zmieszanych 🗑️ Wystaw czarny pojemnik jutro! ⬛⬛⬛')
        if yellowDATomorrow(dictPlastik):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Pojutrze odbiór plastiku/metalu. Wystaw żółty worek jutro! 🟨🟨🟨')
        if blueDATomorrow(dictPapier):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Pojutrze odbiór papieru. Wystaw niebieski worek jutro! 🟦🟦🟦')
        if greenDATomorrow(dictSzklo):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Pojutrze odbiór szkła. Wystaw zielony worek jutro! 🟩🟩🟩')
        if brownDATomorrow(dictBIO):
            requests.post('https://ntfy.sh/<yourNotificationChannel>', 'Pojutrze odbiór odpadów BIO 🗑️ Wystaw brązowy pojemnik jutro! 🟫🟫🟫')
        break
    except requests.exceptions.ConnectionError:
        logFileDir = os.path.dirname(os.path.abspath(__file__))
        logging.basicConfig(filename=str(logFileDir) + '/programLog.txt',level=logging.ERROR, format=' %(asctime)s -  %(levelname)s -  %(message)s')
        logging.error('Connection error! Retrying in 10 minutes...')
        # if no internet, wait for 10 minutes then repeat
        sleep(600)