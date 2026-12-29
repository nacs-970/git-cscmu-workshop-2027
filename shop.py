from dotenv import load_dotenv

from pricing import get_price

load_dotenv()

print("A 100 baht order costs:", get_price(100))
