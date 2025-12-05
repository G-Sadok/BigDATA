import pandas as pd
from dotenv import load_dotenv
import os
import feedparser
import time

load_dotenv()

rss_dataset_filepath = os.getenv("RSS_DATASET_FILEPATH")

def load_data_to_rss():
    """
    add new data to rss.csv each 6 hours
    """

    seconds = 6 * 60 * 60

    while True:

        try:
            print("\nProgram started...\n")

            rss_flux = [
                "https://www.franceinfo.fr/france.rss",
                "https://www.franceinfo.fr/politique.rss",
                "https://www.franceinfo.fr/societe.rss",
                "https://www.franceinfo.fr/faits-divers.rss",
                "https://www.franceinfo.fr/societe/justice.rss",
                "https://www.franceinfo.fr/monde.rss",
                "https://www.franceinfo.fr/monde/afrique.rss",
                "https://www.franceinfo.fr/monde/ameriques.rss",
                "https://www.franceinfo.fr/monde/asie.rss",
                "https://www.franceinfo.fr/monde/europe.rss",
                "https://www.franceinfo.fr/monde/proche-orient.rss",
                "https://www.franceinfo.fr/environnement.rss",
                "https://www.franceinfo.fr/economie.rss",
                "https://www.franceinfo.fr/economie/tendances.rss",
                "https://www.franceinfo.fr/economie/entreprises.rss",
                "https://www.franceinfo.fr/economie/bourse/marches.rss",
                "https://www.franceinfo.fr/economie/immobilier.rss",
                "https://www.franceinfo.fr/sports.rss",
                "https://www.franceinfo.fr/sports/foot.rss",
                "https://www.franceinfo.fr/sports/rugby.rss",
                "https://www.franceinfo.fr/sports/auto-moto/formule-1.rss",
                "https://www.franceinfo.fr/decouverte.rss",
                "https://www.franceinfo.fr/sciences.rss",
                "https://www.franceinfo.fr/sante.rss",
                "https://www.franceinfo.fr/animaux.rss",
                "https://www.franceinfo.fr/culture.rss",
                "https://www.franceinfo.fr/economie/medias.rss",
                "https://www.franceinfo.fr/culture/cinema.rss",
                "https://www.franceinfo.fr/culture/musique.rss",
                "https://www.franceinfo.fr/culture/arts-expos.rss",
                "https://www.franceinfo.fr/internet.rss"
            ]

            count = 0

            work = pd.DataFrame(pd.read_csv(rss_dataset_filepath))

            for flux in rss_flux:

                rss = feedparser.parse(flux)


                for data in rss.entries:

                    if "title" in data and "summary" in data:

                        if not (data["title"] in work["titre"].values and data["summary"] in work["description"].values):
                            temp = {
                                    "titre": data["title"],
                                    "description": data["summary"]
                                }

                            work.loc[len(work)] = temp
                            count = count +1

            print(f"Data fetched successfully. {count} new data founded\n")
            work.to_csv(rss_dataset_filepath, index=False)

            print(f"Program will pause for {delay_seconds} seconds (6 hours).")
            time.sleep(seconds)
            print("Program execution resumes after 6 hours.")

        except Exception as e:
            print(f"An exception as occurred: {e}")
            exit()