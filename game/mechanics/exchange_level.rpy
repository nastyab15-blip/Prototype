# ===============================
# Уровень 13: обменник. Игрок выбирает свой предмет и меняет его на предмет такой же или более высокой редкости с комиссией золотом
# ===============================

init python:

    # Стоимость обмена по редкости предмета
    EXCHANGE_FEES = {
        "common": 10,
        "rare": 25,
        "epic": 50,
        "legendary": 100,
    }

    # Числовой ранг редкости для сравнения предметов
    RARITY_RANKS = {
        "common": 0,
        "rare": 1,
        "epic": 2,
        "legendary": 3,
    }

    # Получение редкости предмета
    def exchange_item_rarity_id(item):
        return get_item_data(item).get("rarity", "common")

    # Получение комиссии за обмен предмета
    def exchange_fee_for_item(item):
        rarity = exchange_item_rarity_id(item)
        return EXCHANGE_FEES.get(rarity, 10)

    # Выбор до 3 случайных предметов игрока
    def exchange_random_player_indices():
        if not player_inventory:
            return []

        indices = list(range(len(player_inventory)))
        renpy.random.shuffle(indices)
        return indices[:3]

    # Формирование списка предметов для обмена
    def exchange_offer_items(source_item):
        source_id = get_item_data(source_item).get("id")
        source_rarity = exchange_item_rarity_id(source_item)
        source_rank = RARITY_RANKS.get(source_rarity, 0)

        possible_items = [
            item
            for item in all_game_items()
            if item.get("id") != source_id and RARITY_RANKS.get(item.get("rarity", "common"), 0) >= source_rank
        ]

        renpy.random.shuffle(possible_items)
        return possible_items[:9]

    # Выполнение обмена предмета
    def exchange_apply(player_item_index, offered_item):
        global player_coins

        fee = exchange_fee_for_item(offered_item)

        # Проверка корректности индекса предмета
        if player_item_index < 0 or player_item_index >= len(player_inventory):
            return False

        # Проверка достаточного количества золота
        if player_coins < fee:
            return False

        # Списание комиссии
        player_coins -= fee

        # Удаление старого предмета
        player_inventory.pop(player_item_index)

        # Выдача нового предмета
        player_inventory.append(make_inventory_item(offered_item.get("id")))
        return True


# Кнопка отображения предмета
screen exchange_item_button(item, action, selected=False, card_width=190, card_height=230, image_size=82):
    button:
        xsize card_width
        ysize card_height
        padding (10, 10)
        background Solid("#555555EE" if selected else "#333333DD")
        hover_background Solid("#6b6b6bEE")
        action action

        vbox:
            spacing 6
            xalign 0.5

            # Иконка предмета
            add inventory_item_image(item):
                xysize (image_size, image_size)
                xalign 0.5

            # Название предмета
            text "[inventory_item_name(item)]":
                size 16
                color "#ffffff"
                xmaximum card_width - 24
                text_align 0.5
                xalign 0.5

            # Редкость предмета
            text "[inventory_item_rarity(item)]":
                size 14
                color "#dddddd"
                xalign 0.5

            # Ценность предмета
            text "ценность: [inventory_item_value(item)]":
                size 14
                color "#ffdd66"
                xalign 0.5


# Основной экран обменника
screen exchange_screen(player_indices, selected_player_index, offer_items, exchanges_left, message, popup_old_item=None, popup_new_item=None):
    modal True
    zorder 250

    # Затемнение фона
    add Solid("#00000088")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1220
        ysize 820
        padding (28, 24)
        background Solid("#666666EE")

        vbox:
            spacing 10

            hbox:
                xfill True

                # Заголовок
                text "Обменник" size 38 color "#ffffff"

                # Кнопка выхода
                textbutton "Уйти":
                    xalign 1.0
                    text_size 24
                    action Return(("leave", None))

            # Информация об оставшихся обменах
            text "Можно обменять до 3 предметов. Осталось обменов: [exchanges_left]. Золото: [player_coins]" size 22 color "#ffffff"

            # Сообщение интерфейса
            if message:
                text "[message]" size 20 color "#ffdd66"
            else:
                text "Выберите один из ваших предметов сверху, затем предмет для обмена снизу." size 20 color "#eeeeee"

            # Заголовок списка предметов игрока
            text "Ваши предметы" size 24 color "#ffffff"

            hbox:
                spacing 16
                xalign 0.5

                # Отображение предметов игрока
                for inventory_index in player_indices:
                    if inventory_index < len(player_inventory):
                        $ item = player_inventory[inventory_index]
                        use exchange_item_button(item, Return(("select", inventory_index)), selected_player_index == inventory_index)

            # Заголовок списка обмена
            text "Предметы для обмена" size 24 color "#ffffff"

            # Если предмет не выбран
            if selected_player_index is None:
                null height 120
                text "Сначала выберите предмет игрока." size 24 color "#ffffff" xalign 0.5
            else:
                viewport:
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    xfill True
                    ysize 300

                    vpgrid:
                        cols 6
                        spacing 10

                        # Отображение предметов для обмена
                        for offered_item in offer_items:
                            $ fee = exchange_fee_for_item(offered_item)
                            $ fee_color = "#66ff66" if player_coins >= fee else "#ff6666"
                            frame:
                                xsize 180
                                ysize 240
                                padding (0, 0)
                                background None

                                vbox:
                                    spacing 10
                                    xfill True

                                    use exchange_item_button(offered_item, Return(("exchange", offered_item)), False, 180, 185, 68)

                                    # Стоимость обмена
                                    text "Комиссия: [fee]г":
                                        size 15
                                        color fee_color
                                        xalign 0.5

    # Окно успешного обмена
    if popup_old_item is not None and popup_new_item is not None:
        add Solid("#00000088")

        frame:
            xalign 0.5
            yalign 0.5
            xsize 620
            padding (35, 30)
            background Solid("#666666F2")

            vbox:
                spacing 16
                xalign 0.5

                text "Обмен выполнен!" size 36 color "#ffffff" xalign 0.5

                # Информация о замене предмета
                text "Вы обменяли \"[popup_old_item]\" на \"[popup_new_item]\".":
                    size 24
                    color "#ffffff"
                    xmaximum 540
                    text_align 0.5
                    xalign 0.5

                # Закрытие popup
                textbutton "Ок":
                    xalign 0.5
                    text_size 24
                    action Return(("popup_ok", None))


# Старт обменника
label exchange_start:

    # Проверка наличия предметов
    if len(player_inventory) == 0:
        "У вас нет предметов для обмена."
        return

    # Начальные параметры обменника
    $ exchange_left = 3
    $ exchange_message = ""
    $ exchange_selected_index = None
    $ exchange_player_indices = exchange_random_player_indices()
    $ exchange_offers = []
    $ exchange_offer_cache = {}
    $ exchange_popup_old_item = None
    $ exchange_popup_new_item = None

    jump exchange_core

# Основной цикл обменник
label exchange_core:

    # Проверка лимита обменов
    if exchange_left <= 0:
        "На сегодня обмены закончились."
        return

    # Проверка наличия предметов
    if len(player_inventory) == 0:
        "У вас больше нет предметов для обмена."
        return

    # Обновление списка предметов игрока
    if len(exchange_player_indices) == 0:
        $ exchange_player_indices = exchange_random_player_indices()

    # Открытие экрана обмена
    call screen exchange_screen(exchange_player_indices, exchange_selected_index, exchange_offers, exchange_left, exchange_message, exchange_popup_old_item, exchange_popup_new_item)
    $ exchange_result, exchange_value = _return

    # Закрытие popup
    if exchange_result == "popup_ok":
        $ exchange_popup_old_item = None
        $ exchange_popup_new_item = None
        jump exchange_core

    # Выход из обменника
    if exchange_result == "leave":
        return

    # Выбор предмета игрока
    if exchange_result == "select":
        $ exchange_selected_index = exchange_value

        # Кэширование предложений обмена
        if exchange_selected_index not in exchange_offer_cache:
            $ exchange_offer_cache[exchange_selected_index] = exchange_offer_items(player_inventory[exchange_selected_index])

        $ exchange_offers = exchange_offer_cache[exchange_selected_index]
        $ exchange_message = "Выберите предмет снизу для обмена."
        jump exchange_core

    # Выполнение обмена
    if exchange_result == "exchange":

        # Проверка выбора предмета
        if exchange_selected_index is None:
            $ exchange_message = "Сначала выберите предмет игрока."
            jump exchange_core

        $ exchange_fee = exchange_fee_for_item(exchange_value)

        # Проверка золота
        if player_coins < exchange_fee:
            $ exchange_message = "Недостаточно золота. Нужно [exchange_fee]г."
            jump exchange_core

        # Сохранение названий предметов
        $ exchange_old_name = inventory_item_name(player_inventory[exchange_selected_index])
        $ exchange_new_name = inventory_item_name(exchange_value)

        # Попытка обмена
        $ exchange_success = exchange_apply(exchange_selected_index, exchange_value)

        if exchange_success:

            # Уменьшение количества обменов
            $ exchange_left -= 1

            # Сброс состояния
            $ exchange_selected_index = None
            $ exchange_player_indices = exchange_random_player_indices()
            $ exchange_offers = []
            $ exchange_offer_cache = {}
            $ exchange_message = ""

            # Данные popup окна
            $ exchange_popup_old_item = exchange_old_name
            $ exchange_popup_new_item = exchange_new_name
        else:
            $ exchange_message = "Обмен не удался."

        jump exchange_core