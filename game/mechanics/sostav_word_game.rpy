# -*- coding: utf-8 -*-

define e = Character('-')

# Изображения
image wopr1 = im.Scale("images/words_game/wopr.png", 50, 50)
image wopr2 = im.Scale("images/words_game/wopr1.png", 50, 50)


image small_icon = im.Scale("images/words_game/strel.png", 70, 70)
image small_icon1 = im.Scale("images/words_game/strel1.png", 70, 70)

# Игровые переменные
default check_performed = False
default correct = False
default coins_reward = 0


# Инициализация Python функций
init python:
    import random

    def unik_index(k_ind, user_ind):
        while True:
            index = random.randint(0, k_ind - 1)
            if index not in user_ind:
                user_ind.append(index)
                return index

    def check():
        global check_performed, correct, player_lives
        check_performed = True
        if "".join(player_input) == word:
            correct = True
        else:
            correct = False
            if player_lives > 0 or sacrifice_buffs.get("temp_hearts", 0) > 0:
                sacrifice_take_damage(1)

    def add_letter(letter):
        if not check_performed and len(player_input) < len(word):
            player_input.append(letter)
            letters.remove(letter)

    def remove_letter(index):
        if index < len(player_input):
            letter = player_input.pop(index)
            letters.append(letter)
            letters.sort()

    def remove_last_letter():
        if player_input:
            letter = player_input.pop()
            letters.append(letter)
            letters.sort()

# ======================
# Лейблы мини-игры
# ======================

label swg_start:
    $ lives_input=player_lives
    $ namber = 0
    $ cor_namber = 0
    $ incor_namber = 0
    $ index_was = []
    $ k_ind = len(slov_1)
    scene bg black
    e "Составление слов по буквам.\nБудет показано слово на русском, задача - побуквенно ввести его перевод"
    jump swg_next_word

label swg_next_word:
    # Проверка окончания слов на уровне
    if namber >= vvod_slozn or not sacrifice_can_continue():
        jump swg_end_round

    if check_performed:
        if correct:
            $ cor_namber += 1
        else:
            $ incor_namber += 1

    $ check_performed = False
    $ correct = False
    $ namber += 1
    $ player_input = []
    $ letters = []
    $ index = unik_index(k_ind, index_was)

    $ translation = slov_1[index][2]   # Текущий перевод русский
    $ string = slov_1[index][1]
    $ words = string.split()
    $ word = ' '.join(words[1:]) # английский

    python:
        letters = list(word)
        letter_set = list("abcdefghijklmnopqrstuvwxyz")
        random_letters = random.choices(letter_set, k=5)
        letters.extend(random_letters)
        random.shuffle(letters)
    $ letters = letters

    call screen swg_game_screen

label swg_end_round:
    if not sacrifice_can_continue():
        "У вас закончились жизни! Начать заново?"
        menu:
            "Начать уровень заново":
                $ player_lives = lives_input
                $ namber = 0
                jump swg_start
            "Выйти из мини-игры (Только для тестов, позже действие будет отключено)":
                return
    else:
        "Поздравляем! Мини-уровень завершен."
        $ coins_reward = renpy.random.randint(50, 100)
        $ coins_base, coins_bonus, coins_total = sacrifice_add_coins(coins_reward)
        $ player_lives += min(player_lives + 1, 5)  # добавляем жизнь, максимум 5
        "Вы получили [coins_base] монет!"
        if coins_bonus > 0:
            "Баф удвоения золота сработал: +[coins_bonus] монет. Итого: [coins_total]."
        return

# ======================
# Экран игры
# ======================

screen swg_game_screen:
    key "K_RETURN" action If(check_performed, Jump("swg_next_word"), [Function(check), Show("swg_game_screen")])
    key "K_BACKSPACE" action [Function(remove_last_letter), Show("swg_game_screen")]

    for letter in letters:
        key letter action [Function(add_letter, letter), Show("swg_game_screen")]

    imagebutton:
        idle "wopr1"
        hover "wopr2"
        xalign 0.5
        yalign 0.9
        action Show("swg_spravka")

    imagebutton:
        idle "small_icon"
        hover "small_icon1"
        xalign 0.5
        yalign 0.8
        if check_performed:
            action Jump('swg_next_word')
        else:
            action [Function(check), Show("swg_game_screen")]

    frame:
        padding (10,10)
        xsize 400
        ysize 100
        xalign 0.25
        yalign 0.3
        has fixed:
            if check_performed and not correct:
                text "[translation]" xalign 0.5 yalign 0.5 size 30 color "#FF0000"
            elif check_performed and correct:
                text "[translation]" xalign 0.5 yalign 0.5 size 30 color "#00FF00"
            else:
                text "[translation]" xalign 0.5 yalign 0.5 size 30

    frame:
        padding (10,10)
        xsize 400
        ysize 100
        xalign 0.75
        yalign 0.3
        hbox:
            for i in range(len(word)):
                if i < len(player_input):
                    if check_performed and not correct:
                        text "[player_input[i]]" size 30 color "#FF0000"
                    elif check_performed and correct:
                        text "[player_input[i]]" size 30 color "#00FF00"
                    else:
                        textbutton "[player_input[i]]" action [Function(remove_letter, i), Show("swg_game_screen")] style "button_style"
                else:
                    text "_" size 30
            xalign 0.5
            yalign 0.5

    frame:
        padding (10,10)
        xsize 550
        ysize 150
        xalign 0.5
        yalign 0.55
        hbox:
            for letter in letters:
                button:
                    action [Function(add_letter, letter), Show("swg_game_screen")]
                    text letter size 30
            xalign 0.5
            yalign 0.5

    if check_performed:
        if correct:
            text "Верно!" xalign 0.5 yalign 0.1 color "#00FF00" size 30
        else:
            text "Неверно! ❤️ Жизни: [player_lives]" xalign 0.5 yalign 0.1 color "#FF0000" size 30
            text "[word]" xalign 0.5 yalign 0.15 color "#00FF00" size 30

screen swg_spravka:
    modal True
    frame:
        padding (10,10)
        xsize 500
        ysize 180
        xalign 0.09
        yalign 0.9
        vbox:
            text "\n{size=17}Вы можете вводить с клавиатуры только буквы, предложенные для составления этого слова.\nИспользуйте английскую раскладку и нижний регистр"
            textbutton "Закрыть окно" action Hide("swg_spravka") xalign 0.5 yalign 0.5

style button_style:
    size 10
