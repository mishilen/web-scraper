from bs4 import BeautifulSoup
import csv
import requests 

def main() -> None:
    url = r'https://realpython.github.io/fake-jobs/'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    data = scrap_data(soup)
    to_csv(data)


def scrap_data(parsed):
    main_content = parsed.select("div.media-content")
    sub_content = parsed.select("div.content")
    footer_content = parsed.select("footer a")
    cleaned_data = list() 

    for main, sub, foot in zip(main_content, sub_content, footer_content):
        title = main.select_one("h2.title").get_text(strip=True)
        company = main.select_one("h3.company").get_text(strip=True)
        location = sub.select_one("p.location").get_text(strip=True)
        time = sub.select_one("p time").get_text(strip=True)
        href = foot['href']

        cleaned_data.append({
            'Job_Title' : title,
            'Company' : company,
            "Location" : location,
            "Date_Posted" : time,
            "URL" : href
        })

    return cleaned_data


def to_csv(data):
    with open("jobs_collection.csv", "w") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


if __name__ == "__main__":
    main()