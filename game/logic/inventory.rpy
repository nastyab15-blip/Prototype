# ===============================
# Система Инвентарь
# ===============================



init python:
    rarity_labels = {                   #   Cловарь перевода редкости
        "common": "обычный",
        "rare": "редкий",
        "epic": "эпический",
        "legendary": "легендарный",
    }

    rarity_values = {                   # ценность предметов по редкости
        "common": 25,
        "rare": 50,
        "epic": 100,
        "legendary": 200,
    }

    game_items = {                      # база всех возможных предметов в игре
        "inventory_item_01": {
            "id": "inventory_item_01",
            "name": "Кольцо С Рубином",
            "rarity": "common",
            "value": 25,
            "description": "Златое кольцо древней ковки, украшенное крупным рубином",
            "image": "images/inventory/ring.png",
        },

        "inventory_item_02": {
            "id": "inventory_item_02",
            "name": "Флакон Кровавого Эликсира",
            "rarity": "common",
            "value": 25,
            "description": "Простой флакон, исцеляет раны.",
            "image": "images/inventory/pngwing.com (2).png",
        },
        "inventory_item_03": {
            "id": "inventory_item_03",
            "name": "Старинная Монета",
            "rarity": "rare",
            "value": 50,
            "description": "Редкий предмет с заметной ценностью.",
            "image": "images/inventory/pngwing.com (3).png",
        },
        "inventory_item_04": {
            "id": "inventory_item_04",
            "name": "Лунный Камень",
            "rarity": "rare",
            "value": 50,
            "description": "Редкий камень, который ценят торговцы.",
            "image": "images/inventory/pngwing.com (4).png",
        },
        "inventory_item_05": {
            "id": "inventory_item_05",
            "name": "Гримуар Алого Знания",
            "rarity": "rare",
            "value": 50,
            "description": "Редкая вещь, фолиант связанный с тайными знаниями.",
            "image": "images/inventory/pngwing.com (5).png",
        },
        "inventory_item_06": {
            "id": "inventory_item_06",
            "name": "Северный Боевой Топор",
            "rarity": "epic",
            "value": 100,
            "description": "Сильный предмет с магическим следом.",
            "image": "images/inventory/pngwing.com (6).png",
        },
        "inventory_item_07": {
            "id": "inventory_item_07",
            "name": "Рогатый Шлем Ужаса",
            "rarity": "epic",
            "value": 100,
            "description": "Излучает ауру древней тёмной силы. Редкий и ценный предмет.",
            "image": "images/inventory/pngwing.com (7).png",
        },
        "inventory_item_08": {
            "id": "inventory_item_08",
            "name": "Чёрный Лук Ужаса",
            "rarity": "epic",
            "value": 100,
            "description": "Эпический предмет высокой ценности.",
            "image": "images/inventory/pngwing.com (8).png",
        },
        "inventory_item_09": {
            "id": "inventory_item_09",
            "name": "Королевская реликвия",
            "rarity": "legendary",
            "value": 200,
            "description": "Легендарная находка для важных сделок.",
            "image": "images/inventory/pngwing.com (9).png",
        },
        "inventory_item_10": {
            "id": "inventory_item_10",
            "name": "Древний артефакт",
            "rarity": "legendary",
            "value": 200,
            "description": "Очень ценный предмет древнего происхождения.",
            "image": "images/inventory/pngwing.com (10).png",
        },
        "inventory_item_11": {
            "id": "inventory_item_11",
            "name": "Чёрная броня",
            "rarity": "legendary",
            "value": 200,
            "description": "Тяжёлая броня редчайшей работы.",
            "image": "images/inventory/vecteezy_black-warrior-armor-game-ai-generated_31782212.png",
        },
        "inventory_item_12": {
            "id": "inventory_item_12",
            "name": "Запечатанное зелье",
            "rarity": "rare",
            "value": 50,
            "description": "Зелье в тёмной бутылке с печатью.",
            "image": "images/inventory/—Pngtree—enchanted black potion bottle sealed_23950951.png",
        },
    }


    game_item_order = [                 # порядок отображения предметов во вкладке “Все предметы”
        "inventory_item_01",
        "inventory_item_02",
        "inventory_item_03",
        "inventory_item_04",
        "inventory_item_05",
        "inventory_item_06",
        "inventory_item_07",
        "inventory_item_08",
        "inventory_item_09",
        "inventory_item_10",
        "inventory_item_11",
        "inventory_item_12",
    ]

# Эта функция получает данные предмета
    def get_item_data(item):
        if isinstance(item, dict):
            return item

        if isinstance(item, str) and item in game_items:
            return game_items[item]

        return {
            "id": str(item),
            "name": str(item),
            "rarity": "common",
            "value": rarity_values["common"],
            "description": "Предмет без описания.",
            "image": "images/svitok.png",
        }


# Создаёт копию предмета для инвентаря игрока
    def make_inventory_item(item_id, rarity=None, value=None):
        base = dict(get_item_data(item_id))

        if rarity is not None:
            base["rarity"] = rarity

        if value is not None:
            base["value"] = value
        else:
            base["value"] = base.get("value", rarity_values.get(base.get("rarity", "common"), 0))

        return base


# Функции получения данных

    def inventory_item_name(item):                                          # Возвращает название предмета
        return get_item_data(item).get("name", "Неизвестный предмет")

    def inventory_item_rarity(item):                                        # Возвращает редкость предмета на русском
        rarity = get_item_data(item).get("rarity", "common")
        return rarity_labels.get(rarity, str(rarity))

    def inventory_item_value(item):                                         # Возвращает редкость предмеиа
        data = get_item_data(item)
        rarity = data.get("rarity", "common")
        return data.get("value", rarity_values.get(rarity, 0))

    def inventory_item_description(item):                                   # Возвращает описание предмета
        return get_item_data(item).get("description", "")

    def inventory_item_image(item):                                         # Возвращает описание предмета
        return get_item_data(item).get("image", "images/svitok.png")

    def all_game_items():                                                   # Возвращает список всех предметов из базы в правильном порядке                
        return [game_items[item_id] for item_id in game_item_order if item_id in game_items]


style hud_inventory_button is default:   # визуал
    background None
    hover_background None
    padding (0, 0)
    ypadding 0

style hud_inventory_button_text is default: # визуал
    size 28
    color "#ffffff"
    hover_color "#ffff00"


screen inventory_item_card(item):                               # карточка одного предмета
    $ item_name = inventory_item_name(item)
    $ item_rarity = inventory_item_rarity(item)
    $ item_value = inventory_item_value(item)
    $ item_description = inventory_item_description(item)
    $ item_image = inventory_item_image(item)

    frame:
        xsize 220
        ysize 300
        padding (12, 12)
        background Solid("#3f3f3fDD")

        vbox:
            spacing 8
            xalign 0.5

            add item_image:
                xysize (100, 100)
                xalign 0.5

            text "[item_name]":
                size 20
                color "#ffffff"
                xalign 0.5
                text_align 0.5
                xmaximum 190

            text "[item_rarity]":
                size 18
                color "#d8d8d8"
                xalign 0.5

            text "ценность: [item_value]":
                size 18
                color "#ffdd66"
                xalign 0.5

            text "[item_description]":
                size 15
                color "#eeeeee"
                xmaximum 190
                text_align 0.5
                xalign 0.5


screen inventory_screen():                  # главное окно инвентаря
    modal True
    zorder 300                          # Инвентарь показывается поверх карты
    default inventory_tab = "owned"     #По умолчанию открыта вкладка “Мои предметы”

    add Solid("#00000088")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 820
        ysize 620
        padding (30, 25)
        background Solid("#666666EE")

        vbox:
            spacing 18

            hbox:
                xfill True

                text "Инвентарь" size 38 color "#ffffff"

                textbutton "Закрыть":
                    xalign 1.0
                    text_size 24
                    action Hide("inventory_screen")

            hbox:
                spacing 12

                textbutton "Мои предметы ([len(player_inventory)])":
                    text_size 24
                    selected inventory_tab == "owned"
                    action SetScreenVariable("inventory_tab", "owned")

                textbutton "Все предметы":
                    text_size 24
                    selected inventory_tab == "all"
                    action SetScreenVariable("inventory_tab", "all")

            if inventory_tab == "owned":
                if len(player_inventory) == 0:
                    null height 120
                    text "Инвентарь пуст." size 28 color "#ffffff" xalign 0.5
                else:
                    viewport:
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        xfill True
                        ysize 440

                        vpgrid:
                            cols 3
                            spacing 16

                            for item in player_inventory:               # Показываем предметы в вкладке “Мои предметы”
                                use inventory_item_card(item)
            else:
                viewport:
                    mousewheel True
                    draggable True
                    scrollbars "vertical"
                    xfill True
                    ysize 440

                    vpgrid:
                        cols 3
                        spacing 16

                        for item in all_game_items():                    # Показываем предметы в вкладке “Все предметы”
                            use inventory_item_card(item)
