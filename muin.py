import random

words_by_level = {
    "easy": ["кот🐱", "собака🐶", "яблоко🍎", "молоко🥛", "солнце🔆"],
    "medium": ["банан🍌", "школа🏫", "друг✌️", "жёлтый💛","окно"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

translations = {
    "кот🐱": "cat",
    "собака🐶а": "dog",
    "яблоко🍎": "apple",
    "молоко🥛": "milk",
    "солнце🔆": "sun",
    "школа🏫": "banana",
    "школа🏫": "school",
    "друг✌️": "friend",
    "жёлтый💛": "yellow",
    "окно": "window",
    "технология": "technology",
    "университет": "university",
    "информация": "information",
    "произношение": "pronunciation",
    "воображение": "imagination"
}

score = 0
mistakes = 0

level = input("Выбери уровень (easy / medium / hard): ").lower()

while mistakes < 3:
    word = random.choice(words_by_level[level])
    translation = translations[word]

    print("Слово:", word)
    recognized = input("Введи перевод на английском: ")
    recognized = recognized.lower()

    if recognized == translation:
        score += 1
        print("Верно! Счёт:", score)
    else:
        mistakes += 1
        print("⚠️Ошибка! Правильно:", translation)
        print("⚠️Ошибок:", mistakes)

print("Game Over! Твой счёт:", score)