import  requests, logging, time, schedule
from datetime import datetime

logging.basicConfig(
    filename="superviseur.log",
    level= logging.INFO,
    format= "%(asctime)s - %(levelname)s - %(message)s"
)

class SuperviseurWeb:
    def __init__(self, sites):
        self.sites = sites

    def verifier_sites(self, url):
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                logging.info(f" {url} marche correctement (200 OK)")
                print(f"{datetime.now()} - {url} marche correctement")
            else:
                logging.warning(f"{url} repond avec {r.status_code}")
                print(f"{datetime.now()} - {url} repond avec {r.status_code}")
        except requests.exceptions.RequestException as e:
            logging.error(f" {url} ne fonctionne pas correctement : {e}")
            print(f"{datetime.now()} - {url} ne fonctionne pas correctement")
    

    def run(self):
        for site in self.sites:
            self.verifier_sites(site)

if __name__ == "__main__":
    # Liste des sites a surveiller
    sites = ["http://localhost", "http://127.0.0.1:8080"]
    sup = SuperviseurWeb(sites)

    # Verification toutes les 5 minutes
    schedule.every(5).minutes.do(sup.run)

    print(" Superviseur lance ! Verification toutes les 5 minutes...")
    while True:
        schedule.run_pending()
        time.sleep(1)
