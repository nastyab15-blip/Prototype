# Начало мини-игры
label words_game_start:
    $ Part_ = 0
    $ lives_input= player_lives
    jump words_game_core

label words_game_core:
    $ total_rounds = 5  # всего 5 раундов
    jump words_start

label words_start:
    $ quick_menu = False
    $ raund = 0
    $ cnt_slov = len(slov_1)
    $ cnt_bt = 5  # слов за раунд
    $ Part_ = 0
    jump Part

label Part:
    # Проверяем, закончились ли жизни (с гарантией неотрицательного значения)
    if not sacrifice_can_continue():
        $ player_lives = 0
        "У вас закончились жизни! Начать заново?"
        menu:
            "Начать уровень заново":
                $ player_lives = lives_input
                $ Part_ = 0
                jump words_start
            "Выйти из мини-игры (Только для тестов, позже действие будет отключено)":
                jump exit_

    # Проверка на завершение мини-игры
    if Part_ >= total_rounds:
        "Поздравляем! Мини-уровень успешно пройден!"
        $ player_lives = min(player_lives + 1, 5)  # добавляем жизнь, максимум 5
        $ coins_reward = renpy.random.randint(50, 100)
        $ coins_base, coins_bonus, coins_total = sacrifice_add_coins(coins_reward)
        "Вы получили [coins_base] монет!"
        if coins_bonus > 0:
            "Баф удвоения золота сработал: +[coins_bonus] монет. Итого: [coins_total]."
        jump exit_

    $ Part_ += 1
    $ cnt_vo = 0
    $ inf_ = "{size=40}{color=#0f0}{b}Партия " + str(Part_)
    $ raund = 0

    call Create_Part(0,0)
    jump step

label step:
    call screen GameSpace
    $ res = _return

    if res == 999:
        $ error = False
        call Povtor
        jump step

    if res >= 200:
        $ num2 = res - 200
        $ i_pr = Work_List_pr[num2]
        $ raund += 1
        if raund == 1:
            $ blok_pr = True
            $ pr_style[num2] = 1

    elif res >= 100:
        $ num1 = res - 100
        $ i_sl = Work_List_sl[num1]
        $ raund += 1
        if raund == 1:
            $ blok_sl = True
            $ sl_style[num1] = 1

    if raund == 2:
        if i_sl == i_pr:
            # Правильное совпадение
            $ sl_style[num1] = 2
            $ pr_style[num2] = 2
            $ cnt_vo += 1
        else:
            # Неправильное совпадение - вычитаем жизнь с проверкой
            $ sl_style[num1] = 3
            $ pr_style[num2] = 3
            $ inf_ = "{size=30}{color=#f00}Попробуйте ещё раз."
            $ error = True
            
            # ИСПРАВЛЕНИЕ: Вычитаем жизнь только если жизни > 0
            if player_lives > 0 or sacrifice_buffs.get("temp_hearts", 0) > 0:
                $ sacrifice_take_damage(1)
            else:
                $ player_lives = 0
                jump Part  # Переходим к проверке окончания игры

        $ sl_stat[num1] = 1
        $ pr_stat[num2] = 1

        $ num1 = 0
        $ num2 = 0
        $ i_sl = 0
        $ i_pr = 0
        $ raund = 0
        $ blok_sl = False
        $ blok_pr = False

        # Проверяем, не закончились ли жизни после вычитания
        if not sacrifice_can_continue():
            jump Part
            
        if cnt_vo == cnt_bt:  # все слова отгаданы
            jump Part

    jump step

label exit_:
    # Возврат в карту или основной скрипт
    $ quick_menu = True
    return

# Дополнительная защита - функция для безопасного изменения жизней
python:
    def change_lives(delta):
        global player_lives
        player_lives = max(0, player_lives + delta)
        return player_lives
