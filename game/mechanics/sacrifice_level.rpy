# ===============================
# Уровень 16: жертвоприношение. Игрок жертвует здоровье, золото или предмет и получает 2 случайных бафа
# ===============================


init python:
    import random

    # Список всех возможных бафов:
    # (id_бафа, отображаемое_название)

    SACRIFICE_BUFFS = [
        ("double_gold_levels", "Удвоение золота на следующие 3 уровня"),
        ("temp_hearts", "Два временных сердца поверх здоровья"),
        ("boss_exp_double", "Опыт за финального босса будет удвоен"),
        ("shop_discount_30", "Скидка 30% в магазинах до конца локации"),
        ("semiboss_guaranteed_item", "После победы над полу-боссом гарантированно выпадет предмет"),
        ("next_item_rarity_up", "Редкость следующего предмета будет выше"),
    ]

    # Проверка и создание необходимых переменных состояния

    def sacrifice_ensure_state():
        global sacrifice_buffs, player_inventory             # Используем глобальные переменные

        # Если словарь бафов отсутствует — создаём
        if "sacrifice_buffs" not in globals() or not isinstance(sacrifice_buffs, dict):
            sacrifice_buffs = {}

        defaults = {
            "double_gold_levels": 0,
            "temp_hearts": 0,
            "boss_exp_double": False,
            "shop_discount_30": False,
            "semiboss_guaranteed_item": False,
            "next_item_rarity_up": False,
        }

        for key, value in defaults.items():
            sacrifice_buffs.setdefault(key, value)

        if "player_inventory" not in globals() or player_inventory is None:         # Если инвентарь отсутствует — создаём пустой список
            player_inventory = []

    # олучение отображаемого имени бафа по его ID
    def sacrifice_buff_name(buff_id):
        for key, name in SACRIFICE_BUFFS:
            if key == buff_id:
                return name
        return buff_id

    def sacrifice_apply_buff(buff_id):      # Применение бафа к игроку
        sacrifice_ensure_state()

        if buff_id == "double_gold_levels":
            sacrifice_buffs["double_gold_levels"] = max(sacrifice_buffs["double_gold_levels"], 3)
        elif buff_id == "temp_hearts":
            sacrifice_buffs["temp_hearts"] += 2
        else:
            sacrifice_buffs[buff_id] = True

    def sacrifice_roll_buffs():         # Случайный выбор двух бафов
        buff_ids = [buff_id for buff_id, name in SACRIFICE_BUFFS]
        rolled = random.sample(buff_ids, 2)

        for buff_id in rolled:
            sacrifice_apply_buff(buff_id)

        return rolled

    def sacrifice_take_damage(amount=1): # Получение урона игроком
        global player_lives

        sacrifice_ensure_state()
        quest_on_damage()

        while amount > 0 and sacrifice_buffs["temp_hearts"] > 0:
            sacrifice_buffs["temp_hearts"] -= 1
            amount -= 1

        if amount > 0:
            player_lives = max(0, player_lives - amount)

        return player_lives

    def sacrifice_can_continue():      # Проверка может ли игрок продолжать игру
        sacrifice_ensure_state()
        return player_lives > 0 or sacrifice_buffs["temp_hearts"] > 0

    def sacrifice_finish_level():           # Завершение уровня
        sacrifice_ensure_state()

        if sacrifice_buffs["double_gold_levels"] > 0:
            sacrifice_buffs["double_gold_levels"] -= 1

        return sacrifice_buffs["double_gold_levels"]

    def sacrifice_add_coins(amount):
        global player_coins

        sacrifice_ensure_state()

        bonus_amount = 0
        if sacrifice_buffs["double_gold_levels"] > 0:
            bonus_amount = amount

        final_amount = amount + bonus_amount
        player_coins += final_amount
        return amount, bonus_amount, final_amount

    def sacrifice_random_item_name():
        sacrifice_ensure_state()
        if not player_inventory:
            return None
        return random.choice(player_inventory)

    def sacrifice_remove_random_item():
        sacrifice_ensure_state()
        if not player_inventory:
            return None

        item_index = random.randrange(len(player_inventory))
        return player_inventory.pop(item_index)


screen sacrifice_screen(gold_cost):         # основной экран уровня
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 760
        padding (35, 35)

        vbox:
            spacing 18
            xalign 0.5

            text "Жертвоприношение" size 42 xalign 0.5
            text "Выберите цену, чтобы получить два случайных бафа." size 26 xalign 0.5
            text "Здоровье: [player_lives]   Золото: [player_coins]   Предметы: [len(player_inventory)]" size 24 xalign 0.5

            null height 10

            textbutton "Принести 1 здоровье":
                xalign 0.5
                text_size 28
                sensitive player_lives > 1
                action Return("health")

            textbutton "Принести [gold_cost] золота":
                xalign 0.5
                text_size 28
                sensitive player_coins >= gold_cost
                action Return("gold")

            textbutton "Принести случайный предмет":
                xalign 0.5
                text_size 28
                sensitive len(player_inventory) > 0
                action Return("item")

            textbutton "Уйти":
                xalign 0.5
                text_size 24
                action Return("leave")


label sacrifice_start:
    $ sacrifice_ensure_state()
    $ sacrifice_gold_cost = renpy.random.randint(25, 100)
    call screen sacrifice_screen(sacrifice_gold_cost)
    $ sacrifice_choice = _return

    if sacrifice_choice == "leave":
        "Вы решили ничего не приносить в жертву."
        return

    if sacrifice_choice == "health":
        $ player_lives -= 1
        "Вы принесли в жертву 1 здоровье."

    elif sacrifice_choice == "gold":
        $ player_coins -= sacrifice_gold_cost
        "Вы принесли в жертву [sacrifice_gold_cost] золота."

    elif sacrifice_choice == "item":
        $ sacrificed_item = sacrifice_remove_random_item()
        if sacrificed_item is None:
            "У вас нет предметов для жертвоприношения."
            return
        $ sacrificed_item_name = inventory_item_name(sacrificed_item)
        "Вы принесли в жертву предмет: [sacrificed_item_name]."

    $ received_buffs = sacrifice_roll_buffs()
    $ first_buff = sacrifice_buff_name(received_buffs[0])
    $ second_buff = sacrifice_buff_name(received_buffs[1])

    "Вы получили баф: [first_buff]."
    "Вы получили баф: [second_buff]."

    return


