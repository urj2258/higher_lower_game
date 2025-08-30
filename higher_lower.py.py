from random import choice

logo = """
 _    _ _       _               
| |  | (_)     | |              
| |__| |_  __ _| |__   ___ _ __ 
|  __  | |/ _` | '_ \ / _ \ '__|
| |  | | | (_| | | | |  __/ |   
|_|  |_|_|\__, |_| |_|\___|_|   
           __/ |                
          |___/                 
"""

vs = """
 _    __    
| |  / /    
| | / /     
| |/ /      
|   (       
| |\ \      
|_| \_\     
"""

data = [
  {"name": "Cristiano Ronaldo", "description": "Footballer", "country": "Portugal", "followers": 660},
  {"name": "Lionel Messi", "description": "Footballer", "country": "Argentina", "followers": 506},
  {"name": "Selena Gomez", "description": "Musician & Actress", "country": "USA", "followers": 418},
  {"name": "Dwayne Johnson", "description": "Actor & Wrestler", "country": "USA", "followers": 393},
  {"name": "Kylie Jenner", "description": "Media Personality & Businesswoman", "country": "USA", "followers": 393},
  {"name": "Ariana Grande", "description": "Musician & Actress", "country": "USA", "followers": 374},
  {"name": "Kim Kardashian", "description": "Media Personality", "country": "USA", "followers": 356},
  {"name": "Beyoncé", "description": "Musician & Actress", "country": "USA", "followers": 310},
  {"name": "Khloé Kardashian", "description": "Media Personality", "country": "USA", "followers": 303},
  {"name": "Nike", "description": "Sportswear Brand", "country": "USA", "followers": 300},
  {"name": "Justin Bieber", "description": "Musician", "country": "Canada", "followers": 294},
  {"name": "Kendall Jenner", "description": "Media Personality", "country": "USA", "followers": 286},
  {"name": "Taylor Swift", "description": "Musician", "country": "USA", "followers": 280},
  {"name": "National Geographic", "description": "Magazine / Explorer Brand", "country": "USA", "followers": 278},
  {"name": "Virat Kohli", "description": "Cricketer", "country": "India", "followers": 274},
  {"name": "Jennifer Lopez", "description": "Musician & Actress", "country": "USA", "followers": 247},
  {"name": "Neymar Jr", "description": "Footballer", "country": "Brazil", "followers": 231},
  {"name": "Nicki Minaj", "description": "Musician", "country": "USA", "followers": 224},
  {"name": "Kourtney Kardashian", "description": "Media Personality", "country": "USA", "followers": 218},
  {"name": "Real Madrid CF", "description": "Football Club", "country": "Spain", "followers": 173}
]

def show(person):
    print(f"{person['name']} ({person['description']}, {person['country']})")

def winner(a, b):
    return "A" if a['followers'] > b['followers'] else "B"

print(logo)
score = 0
a = choice(data)
b = choice(data)

while True:
    show(a)
    print(vs)
    show(b)

    flag = winner(a, b)
    guess = input("Who has more followers? A or B: ").upper()

    if guess == flag:
        score += 1
        print(f"✅ Correct! Score: {score}\n")
        if flag == "A": b = choice(data)
        else: a = choice(data)
    else:
        print(f"❌ Wrong! Final Score: {score}")
        break
