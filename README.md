# Job Application Web Scraper 
This web scraper is a demo project, using a fake job application website. <br>
The scraper extracts information from the website such as the job title, company name, location, date posted, and a link to the full job description.
<br>
This project uses beginner-friendly Python libraries.
This is my submission for the [roadmap.sh project](https://roadmap.sh/projects/job-listings-scraper) by the same name.
## Project structure
All the main scraping has been done in [main](./main.py) file.
<br>
The file has three functions:
<ol>
<li><b>main</b> requests the url and extracts the HTML elements.</li>
<li><b>scrap_data</b> scraps the desired data from the web page, turns each job into a dictionary, and appends it to a list.</li>
<li><b>to_csv</b> saves the data into a csv.</li>
</ol>