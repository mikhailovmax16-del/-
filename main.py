import random
import speech_recognition as sr
from pykakasi import kakasi
import pyaudio

# Словарь японских слов

words_by_level = {
    "easy": {
        "кот": ("猫", "neko"),
        "собака": ("犬", "inu"),
        "яблоко": ("りんご", "ringo"),
        "вода": ("水", "mizu"),
        "солнце": ("太陽", "taiyou"),
        "книга": ("本", "hon"),
        "молоко": ("牛乳", "gyuunyuu"),
        "цветок": ("花", "hana"),
        "дом": ("家", "ie"),
        "кошка": ("ねこ", "neko"),
        "птица": ("鳥", "tori"),
        "рыба": ("魚", "sakana"),
        "кофе": ("コーヒー", "koohii"),
        "чай": ("お茶", "ocha"),
        "мама": ("お母さん", "okaasan"),
        "папа": ("お父さん", "otousan"),
        "ребёнок": ("子供", "kodomo"),
        "день": ("日", "hi"),
        "ночь": ("夜", "yoru"),
        "небо": ("空", "sora"),
        "море": ("海", "umi"),
        "гора": ("山", "yama"),
        "дерево": ("木", "ki"),
        "цвет": ("色", "iro"),
        "красный": ("赤", "aka"),
        "синий": ("青", "ao"),
        "белый": ("白", "shiro"),
        "чёрный": ("黒", "kuro"),
        "большой": ("大きい", "ookii"),
        "маленький": ("小さい", "chiisai")
    },

    "medium": {
        "школа": ("学校", "gakkou"),
        "друг": ("友達", "tomodachi"),
        "машина": ("車", "kuruma"),
        "семья": ("家族", "kazoku"),
        "красивый": ("美しい", "utsukushii"),
        "учитель": ("先生", "sensei"),
        "зима": ("冬", "fuyu"),
        "путешествие": ("旅行", "ryokou"),
        "магазин": ("店", "mise"),
        "больница": ("病院", "byouin"),
        "станция": ("駅", "eki"),
        "работа": ("仕事", "shigoto"),
        "деньги": ("お金", "okane"),
        "время": ("時間", "jikan"),
        "погода": ("天気", "tenki"),
        "весна": ("春", "haru"),
        "лето": ("夏", "natsu"),
        "осень": ("秋", "aki"),
        "комната": ("部屋", "heya"),
        "кухня": ("台所", "daidokoro"),
        "завтрак": ("朝ご飯", "asagohan"),
        "ужин": ("晩ご飯", "bangohan"),
        "интересный": ("面白い", "omoshiroi"),
        "вкусный": ("美味しい", "oishii"),
        "трудный": ("難しい", "muzukashii"),
        "лёгкий": ("簡単", "kantan"),
        "быстрый": ("速い", "hayai"),
        "медленный": ("遅い", "osoi"),
        "новый": ("新しい", "atarashii"),
        "старый": ("古い", "furui")
    },

    "hard": {
        "университет": ("大学", "daigaku"),
        "информация": ("情報", "jouhou"),
        "технология": ("技術", "gijutsu"),
        "воображение": ("想像", "souzou"),
        "произношение": ("発音", "hatsuon"),
        "ответственность": ("責任", "sekinin"),
        "возможность": ("可能性", "kanousei"),
        "искусство": ("芸術", "geijutsu"),
        "независимость": ("独立", "dokuritsu"),
        "окружающая среда": ("環境", "kankyou"),
        "образование": ("教育", "kyouiku"),
        "общество": ("社会", "shakai"),
        "экономика": ("経済", "keizai"),
        "политика": ("政治", "seiji"),
        "культура": ("文化", "bunka"),
        "история": ("歴史", "rekishi"),
        "наука": ("科学", "kagaku"),
        "исследование": ("研究", "kenkyuu"),
        "развитие": ("発展", "hatten"),
        "безопасность": ("安全", "anzen"),
        "отношения": ("関係", "kankei"),
        "впечатление": ("印象", "inshou"),
        "предложение": ("提案", "teian"),
        "решение": ("解決", "kaiketsu"),
        "причина": ("原因", "genin"),
        "результат": ("結果", "kekka"),
        "память": ("記憶", "kioku"),
        "перспектива": ("展望", "tenbou"),
        "доказательство": ("証拠", "shouko"),
        "воображаемый": ("想像上", "souzoujou")
    }
}



# Настройка преобразователя японского языка
kks = kakasi()


# Нормализация текста
def normalize(text):
    return "".join(text.lower().split()).replace("ō", "o")


# Преобразование японского текста в ромадзи
def to_romaji(text):
    result = kks.convert(text)
    romaji = ""

    for item in result:
        romaji += item["hepburn"]

    return normalize(romaji)


# Распознавание речи
def recognize_speech():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\n🎤 Говори по-японски!")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        text = recognizer.recognize_google(
            audio,
            language="ja-JP"
        )

        print("Распознано:", text)

        return to_romaji(text)

    except sr.UnknownValueError:
        print("Не удалось распознать речь.")
        return None

    except sr.WaitTimeoutError:
        print("Время ожидания закончилось.")
        return None

    except sr.RequestError:
        print("Ошибка подключения к сервису распознавания.")
        return None

    except OSError:
        print("Ошибка микрофона.")
        return None


# Выбор уровня сложности
def choose_level():
    print("\n=== ВЫБЕРИ УРОВЕНЬ ===")
    print("1 - Лёгкий")
    print("2 - Средний")
    print("3 - Сложный")

    levels = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    while True:
        choice = input("Твой выбор: ").strip()

        if choice in levels:
            return levels[choice]

        print("Нужно выбрать 1, 2 или 3!")


# Основная игра
def play_game():
    score = 0
    mistakes = 0
    max_mistakes = 3

    level = choose_level()
    words = words_by_level[level].copy()

    print("\n🎮 ИГРА НАЧИНАЕТСЯ!")
    print("Произноси японский перевод русского слова.")
    print("Три ошибки - и игра закончится.")

    while mistakes < max_mistakes:

        if not words:
            words = words_by_level[level].copy()

        russian_word = random.choice(list(words.keys()))

        japanese_word, correct_answer = words.pop(russian_word)

        print("\n----------------------")
        print("Переведи на японский:")
        print("🇷🇺", russian_word)
        print("----------------------")

        answer = recognize_speech()

        if answer is None:
            mistakes += 1
            print("❌ Ошибка!")

        elif normalize(answer) == normalize(correct_answer):
            score += 10
            print("✅ Правильно!")
            print("🇯🇵 Японский:", japanese_word)
            print("Ромадзи:", correct_answer)
            print("+10 очков!")

        else:
            mistakes += 1
            print("❌ Неправильно!")
            print("Твой ответ:", answer)
            print("Правильный ответ:", correct_answer)
            print("Японский:", japanese_word)

        print("\n📊 ТВОЙ РЕЗУЛЬТАТ")
        print("Очки:", score)
        print("Ошибки:", mistakes, "/", max_mistakes)

    print("\n======================")
    print("🏁 ИГРА ОКОНЧЕНА!")
    print("Твой счёт:", score)

    if score >= 100:
        print("Отличный результат!")
    elif score >= 50:
        print("Хорошая работа!")
    else:
        print("Продолжай тренироваться!")

    print("======================")


# Запуск игры
if __name__ == "__main__":
    play_game()