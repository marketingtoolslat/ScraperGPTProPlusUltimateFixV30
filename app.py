
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import shutil

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def form_get():
    return '''
    <form method="post">
        <input name="url" type="text" style="width:600px">
        <input type="submit">
    </form>
    '''

@app.post("/", response_class=HTMLResponse)
async def scrape_facebook(url: str = Form(...)):
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.binary_location = "/usr/bin/google-chrome"

    service = Service("/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=chrome_options)

    driver.get(url)
    html = driver.page_source
    driver.quit()

    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.string if soup.title else "No title found"
    return f"<h2>Page title:</h2><p>{title}</p>"
