import json
from modules.init import pause

with open('bookingsystem/booking.json', 'r') as file:
    booking = json.load(file)
