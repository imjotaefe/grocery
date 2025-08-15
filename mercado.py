import requests
from bs4 import BeautifulSoup
import json
import sys
import re


if len(sys.argv) > 1:
    url = sys.argv[1]
    

response = requests.get(url, headers={"User-Agent":"Mozilla/5.0"})
soup = BeautifulSoup(response.content, "html.parser")


with open('store.json') as file:
    purchaseHistory = json.load(file)

def getItems():
    table = soup.find('table', {'id': 'tabResult'})
    rows = table.find_all('tr')[0:]

    items = []
    

    for row in rows:
        item_name = row.find('span', class_='txtTit2').text.strip()
        unit_price = float(row.find('span', class_='RvlUnit').text.strip().replace('Vl. Unit.:', '').replace(',', '.').strip())
        total_value = float(row.find('span', class_='valor').text.strip().replace(',', '.'))
        quantity = float(row.find('span', class_='Rqtd').text.strip().replace('Qtde.:', '').replace(',', '.').strip())
        unit_type = row.find('span', class_='RUN').text.strip().replace('UN: ', '')

        items.append({
            "name": item_name,
            "valuePaid": total_value,
            "unitPrice": unit_price,
            "typeUnity": unit_type,
            "qtde": quantity
        })
    return items
    
def getTotal():
    table = soup.find('div', {'id': 'totalNota'})
    teste = table.findAll('div', {'id': 'linhaTotal'})
    
    total = teste[3].find('span').text.strip().replace(',', '.')
    
    return float(total)
    
def getDiscount():
    table = soup.find('div', {'id': 'totalNota'})
    teste = table.findAll('div', {'id': 'linhaTotal'})

    discount = teste[2].find('span').text.strip().replace(',', '.')

    return float(discount)
        
def getGroceryName():
    groceryName = soup.find('div', {'class': 'txtTopo'}).text.strip()

    return groceryName
        
def getPaidMethod():
    paidMethod = soup.find('label', {'class': 'tx'}).text.strip()

    return paidMethod
        
def getInvoiceNumber():
    table = soup.find('div', {'id': 'infos'})
    teste = table.findAll('div')[0]
    numero = teste.find(string=re.compile("mero:")).next_element.split('\n')[0] 

    return int(numero)
        
def getInvoiceSerie():
    table = soup.find('div', {'id': 'infos'})
    teste = table.findAll('div')[0]
    serie = teste.find(string=re.compile("rie: ")).next_element.split('\n')[0]  
    
    return int(serie)

def getPurchaseDate():
    table = soup.find('div', {'id': 'infos'})
    teste = table.findAll('div')[0]
    date = teste.find(string=re.compile("Emiss")).next_element.split(' ')[0] 
    
    return date
           
def createNewPurchase():
    newItem = {
        "date": getPurchaseDate(),
        "totalValue": getTotal(),
        "discount": getDiscount(),
        "number": getInvoiceNumber(),
        "serie": getInvoiceSerie(),
        "superMarket": getGroceryName(),
        "paidMethod": getPaidMethod(),
        "items": getItems(),
    }
    return newItem

def saveUpdatedJson(newItem):
    purchaseHistory['purchases'].append(newItem)
    with open('store.json', 'w') as file:
        json.dump(purchaseHistory, file, indent=4)
    
newItem = createNewPurchase()
saveUpdatedJson(newItem)