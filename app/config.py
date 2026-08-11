from dotenv import load_dotenv

import os
load_dotenv()

Database_url = os.getenv("databse_url", "")
SqlAlchamey_url = os.getenv("sqlalchamey_url", "")
Secret_key = os.getenv("SECRET_KEY")