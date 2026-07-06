# ===============================
# Уровень 12: новое название: Доска заданий

# ===============================

init python:
    # Подключаем модуль random для случайной выдачи наград
    import random

    # Словарь с описанием всех доступных заданий
    QUEST_DEFINITIONS = {
        "normal_no_damage": {
            "id": "normal_no_damage",
            "difficulty": "Обычное",
            "title": "Три битвы без урона",
            "description": "Не получите урона при прохождении трёх следующих битв.",
            "reward": "золото",
        },
        "hard_save_gold": {
            "id": "hard_save_gold",
            "difficulty": "Сложное",
            "title": "Накопить 100 золота",
            "description": "Накопите 100 золотых.",
            "reward": "предмет",
        },
        "impossible_no_damage_location": {
            "id": "impossible_no_damage_location",
            "difficulty": "Невозможное",
            "title": "Вся локация без урона",
            "description": "Пройдите всю локацию без получения урона.",
            "reward": "ачивка",
        },
    }

    # Порядок отображения заданий на доске
    QUEST_BOARD_ORDER = [
        "normal_no_damage",
        "hard_save_gold",
        "impossible_no_damage_location",
    ]

    # Коды уровней, которые считаются боевыми
    BATTLE_LEVEL_CODES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # Создаёт копию задания и добавляет к нему служебные параметры
    def quest_make(quest_id):
        quest = dict(QUEST_DEFINITIONS[quest_id])
        quest["failed"] = False

        # Для обычного задания нужно пройти 3 боя без урона
        if quest_id == "normal_no_damage":
            quest["battles_left"] = 3

        # Для сложного задания цель — накопить на 100 золота больше текущего количества
        elif quest_id == "hard_save_gold":
            quest["target_gold"] = player_coins + 100

        # Для невозможного задания задаётся название будущей ачивки
        elif quest_id == "impossible_no_damage_location":
            quest["achievement"] = "Локация без урона"

        return quest

    # Возвращает текст награды для отображения на карточке задания
    def quest_reward_text(quest):
        if quest["id"] == "normal_no_damage":
            return "Награда: случайное золото"
        if quest["id"] == "hard_save_gold":
            return "Награда: случайный предмет"
        if quest["id"] == "impossible_no_damage_location":
            return "Награда: ачивка"

        return "Награда"

    # Делает выбранное задание активным
    def quest_take(quest_id):
        global active_quest
        active_quest = quest_make(quest_id)
        return active_quest

    # Обрабатывает получение урона игроком
    def quest_on_damage():
        global active_quest

        # Если активного задания нет, ничего не делаем
        if active_quest is None:
            return

        # Некоторые задания проваливаются при любом получении урона
        if active_quest["id"] in ("normal_no_damage", "impossible_no_damage_location"):
            active_quest["failed"] = True

    # Завершает задание успешно и показывает сообщение
    def quest_complete(message):
        global active_quest
        active_quest = None
        renpy.say(None, message)

    # Проваливает задание и показывает сообщение
    def quest_fail(message):
        global active_quest
        active_quest = None
        renpy.say(None, message)

    # Выдаёт награду за обычное задание
    def quest_complete_normal():
        gold = random.randint(50, 100)
        base, bonus, total = sacrifice_add_coins(gold)

        # Если действует баф удвоения золота, показываем расширенное сообщение
        if bonus > 0:
            quest_complete("Задание выполнено! Вы получили {} золота. Баф удвоения золота добавил ещё {}. Итого: {}.".format(base, bonus, total))

        # Если бонуса нет, показываем обычное сообщение
        else:
            quest_complete("Задание выполнено! Вы получили {} золота.".format(base))

    # Выдаёт награду за сложное задание
    def quest_complete_hard():
        possible_items = all_game_items()

        # Если в базе есть предметы, выдаём случайный предмет
        if possible_items:
            item = random.choice(possible_items)
            player_inventory.append(make_inventory_item(item.get("id")))
            quest_complete("Задание выполнено! Вы получили предмет: {}.".format(inventory_item_name(item)))

        # Если предметов нет, сообщаем об этом игроку
        else:
            quest_complete("Задание выполнено! Но база предметов пуста.")

    # Выдаёт награду за невозможное задание
    def quest_complete_impossible():
        achievement = active_quest.get("achievement", "Ачивка")

        # Добавляем ачивку, если она ещё не была получена
        if achievement not in completed_achievements:
            completed_achievements.append(achievement)

        quest_complete("Невозможное задание выполнено! Получена ачивка: {}.".format(achievement))

    # Проверяет, выполнено ли активное задание
    def quest_check_completion(level_code=None):
        global active_quest

        # Если активного задания нет, проверять нечего
        if active_quest is None:
            return

        # Если задание уже провалено, завершаем его провалом
        if active_quest.get("failed", False):
            quest_fail("Задание провалено.")
            return

        quest_id = active_quest["id"]

        # Проверка обычного задания
        if quest_id == "normal_no_damage":

            # Если пройден боевой уровень, уменьшаем счётчик оставшихся боёв
            if level_code in BATTLE_LEVEL_CODES:
                active_quest["battles_left"] -= 1

            # Если нужное количество боёв пройдено, выдаём награду
            if active_quest["battles_left"] <= 0:
                quest_complete_normal()

        # Проверка сложного задания
        elif quest_id == "hard_save_gold":

            # Если игрок накопил нужное количество золота, выдаём награду
            if player_coins >= active_quest["target_gold"]:
                quest_complete_hard()

        # Проверка невозможного задания
        elif quest_id == "impossible_no_damage_location":

            # Если игрок дошёл до босса без урона, задание выполнено
            if level_code == "boss":
                quest_complete_impossible()


# Экран карточки одного задания
screen quest_card(quest_id):
    $ quest = QUEST_DEFINITIONS[quest_id]

    frame:
        xsize 300
        ysize 300
        padding (18, 16)
        background Solid("#3f3f3fDD")

        vbox:
            spacing 10

            # Отображение сложности задания
            text "[quest['difficulty']]":
                size 26
                color "#ffdd66"
                xalign 0.5

            # Отображение названия задания
            text "[quest['title']]":
                size 22
                color "#ffffff"
                xalign 0.5
                text_align 0.5
                xmaximum 260

            # Отображение описания задания
            text "[quest['description']]":
                size 18
                color "#eeeeee"
                xmaximum 260
                text_align 0.5
                xalign 0.5

            # Отображение текста награды
            text "[quest_reward_text(quest)]":
                size 18
                color "#66ff66"
                xalign 0.5

            # Кнопка выбора задания
            textbutton "Взять":
                xalign 0.5
                text_size 22
                action Return(quest_id)


# Основной экран доски заданий
screen quest_board_screen():
    modal True
    zorder 250

    # Затемнение фона
    add Solid("#00000088")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1060
        padding (32, 28)
        background Solid("#666666EE")

        vbox:
            spacing 22

            hbox:
                xfill True

                # Заголовок доски заданий
                text "Доска заданий" size 40 color "#ffffff"

                # Кнопка выхода с доски заданий
                textbutton "Уйти":
                    xalign 1.0
                    text_size 24
                    action Return("leave")

            # Если задание уже активно, новое выбрать нельзя
            if active_quest is not None:
                text "У вас уже есть активное задание: [active_quest['title']]" size 24 color "#ffdd66"

            # Если активного задания нет, показываем список заданий
            else:
                text "Выберите одно задание." size 24 color "#ffffff"

                hbox:
                    spacing 22
                    xalign 0.5

                    # Выводим карточки заданий в заданном порядке
                    for quest_id in QUEST_BOARD_ORDER:
                        use quest_card(quest_id)


# Точка входа в событие доски заданий
label quest_board_start:
    call screen quest_board_screen
    $ quest_choice = _return

    # Если игрок нажал "Уйти", просто выходим
    if quest_choice == "leave":
        return

    # Если задание уже есть, новое не берём
    if active_quest is not None:
        return

    # Берём выбранное задание
    $ taken_quest = quest_take(quest_choice)

    # Сообщаем игроку, какое задание он взял
    "Вы взяли задание: [taken_quest['title']]."
    return