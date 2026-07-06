# Определение персонажа (временно)
define qwe = Character(None)

init python:
    # Игровой баланс
    player_lives = 5   # максимум 5 жизней
    player_coins = 100

    
           
screen hud():
    # Расположение в верхней части экрана
    frame:
        background None
        xpadding 10
        ypadding 10
        xalign 0.5
        yalign 0.05
        hbox:
            spacing 30
            # Жизни
            text "❤️ [player_lives]" size 28 color "#f00"
            if sacrifice_buffs.get("temp_hearts", 0) > 0:
                text "💙 [sacrifice_buffs['temp_hearts']]" size 28 color "#55aaff"
            # Монеты
            text "💰 [player_coins]" size 28 color "#ff0"
            textbutton "Инвентарь ([len(player_inventory)])":
                style "hud_inventory_button"
                action Show("inventory_screen")


# Тестовый стартовый код
label start:
    # ----------- место в которое добавлено изначальное добавление предмета в начале игры
    if not starting_inventory_added:
        $ player_inventory.append("inventory_item_01")
        $ starting_inventory_added = True
    # ----------- конец места изначального добавления предмета в начале игры
    show screen map zorder 1
    show screen status_panel zorder 99
    show screen hud zorder 100
    qwe "123"  # Диалог с персонажем zorder 0
    return

label start1:
    show screen status_panel zorder 99
    show screen hud
    qwe "начало игры"
    $ start_visited=True
    jump start
    return

label level_1:
    $ current_level_code = 1
    $ vvod_slozn = 10
    show screen hud
# реплика с названием локации для теста
    qwe "(полубоссы)Боевая система Составление слов по буквам (Код 1)"
    call swg_start
# возврат на стартовый лейбл с картой
    jump return_to_map


label level_2:
    $ current_level_code = 2
    qwe "(полубоссы)Боевая система Сопоставление (Код 2)"
    call words_game_start
    jump return_to_map

label level_3:
    $ current_level_code = 3
    qwe "(полубоссы)Боевая система Предложение (1) (Код 3)"
    jump return_to_map
    return

label level_4:
    $ current_level_code = 4
    qwe "(полубоссы)Боевая система Предложение (2) (Код 4)"
    jump return_to_map
    return

label level_5:
    $ current_level_code = 5
    qwe "(полубоссы)Боевая система Перевод (Код 5)"
    jump return_to_map
    return

label level_6:
    $ current_level_code = 6
    $ vvod_slozn = 5
    qwe "Боевая система Составление (Код 6)"
    call swg_start
    jump return_to_map

label level_7:
    $ current_level_code = 7
    qwe "Боевая система Сопоставление (Код 7)"
    call words_game_start
    jump return_to_map

label level_8:
    $ current_level_code = 8
    qwe "Боевая система Предложение (1) (Код 8)"
    jump return_to_map
    return

label level_9:
    $ current_level_code = 9
    qwe "Боевая система Предложение (2) (Код 9)"
    jump return_to_map
    return

label level_10:
    $ current_level_code = 10
    qwe "Боевая система Перевод (Код 10)"
    jump return_to_map
    return

label level_11:
    $ current_level_code = 11
    qwe "Монетарная система Магазин (Код 11)"
    jump return_to_map
    return

label level_12:
    $ current_level_code = 12
    qwe "Монетарная система Доска заданий (Код 12)"
    call quest_board_start
    jump return_to_map

label level_13:
    $ current_level_code = 13
    qwe "Монетарная система Обменник (Код 13)"
    call exchange_start
    jump return_to_map

label level_14:
    $ current_level_code = 14
    qwe "Загадочная система Рандомные (Код 14)"
    jump random_start

label level_15:
    $ current_level_code = 15
    qwe "Загадочная система Сокровище (Код 15)"
    call treasure_start
    jump return_to_map

label level_16:
    $ current_level_code = 16
    qwe "Загадочная система Жертвоприношение (Код 16)"
    call sacrifice_start
    jump start


label boss:
    $ current_level_code = "boss"
    qwe "Финальный босс"
    $itsall=2
    jump return_to_map
    return

label return_to_map:
    $ quest_check_completion(current_level_code)
    $ current_level_code = None
    $ sacrifice_finish_level()
    jump start

label prodolzenie:
    qwe "Какое-либо продолжение игры"
    jump game_over
    return

label game_over:
    "Игра окончена."  
    return  
