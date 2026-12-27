#!/usr/bin/env python3
def famous_births(scientists):

    sorted_scientists = sorted(scientists.value(), key=lambda person:person["date of birth"])
    for person in sorted_scientists:
        print(f"{person['name']} is a great scientist born on {person['date of birth']}")

women_scientists = {
    "ada": {"name": "Ada Lovelace", "date of birth": "1815"},
    "cecilia": {"name": "Cecilia Payne", "date of birth": "1909"},
    "lise":{"name": "Lise Meitner", "date of birth": "1878"},
    "grace":{"name": "Grace Hopper", "date of birth": "1906"}
}
famous_births(women_scientists)