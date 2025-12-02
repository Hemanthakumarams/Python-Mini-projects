import urllib.request
import json

def country_details(country_name):
    url = f"https://restcountries.com/v3.1/name/{country_name}"
    
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())

        country = data[0]
        print("Name:", country_name)
        print("Capital:", country.get("capital", ["N/A"])[0])
        print("Region:", country.get("region", "N/A"))
        print("Population:", country.get("population", "N/A"))

country_details("India")




"""
| Name        | Capital          | Region | Population | Currency | Languages              |
| ----------- | ---------------- | ------ | ---------- | -------- | ---------------------- |
| Afghanistan | Kabul            | Asia   | 40218234   | AFN      | Pashto, Uzbek, Turkmen |
| Albania     | Tirana           | Europe | 2837743    | ALL      | Albanian               |
| Algeria     | Algiers          | Africa | 44700000   | DZD      | Arabic                 |
| Andorra     | Andorra la Vella | Europe | 77265      | EUR      | Catalan                |
| Angola      | Luanda           | Africa | 32866272   | AOA      | Portuguese             |

"""