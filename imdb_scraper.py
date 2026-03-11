import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

url = "https://www.imdb.com/search/title/?title_type=feature&year=2024-01-01,2024-12-31"
driver.get(url)

time.sleep(5)

movie_names = []
storylines = []

movies = driver.find_elements(By.CLASS_NAME, "ipc-title__text")
plots = driver.find_elements(By.CLASS_NAME, "ipc-html-content-inner-div")

for movie in movies:
    movie_names.append(movie.text)

for plot in plots:
    storylines.append(plot.text)

driver.quit()

df = pd.DataFrame({
    "Movie Name": movie_names[:len(storylines)],
    "Storyline": storylines
})

df.to_csv("data/imdb_movies_2024.csv", index=False)

print("Dataset saved successfully")