# ===============================
# Уровень 15: сокровище. Игрок бьёт сундук, получает золото
# ===============================

init python:
    import random

    # Класс сундука
    class Treasure:
        def __init__(self):
            self.max_hits = 5
            self.hits_left = 5
            self.hp = 15
            self.destroyed = False

        # Выбор урона с шансами
        def roll_damage(self):
            roll = random.randint(1, 100)
            if roll <= 10: return 0
            elif roll <= 30: return 1
            elif roll <= 60: return 2
            elif roll <= 80: return 3
            elif roll <= 90: return 4
            else: return 5

        def hit(self):
            if self.hits_left <= 0:
                return 0
            dmg = self.roll_damage()
            self.hp -= dmg
            self.hits_left -= 1
            if self.hp <= 0:
                self.destroyed = True
            return dmg

        # Получение добычи
        def get_loot(self):
            roll = random.randint(1, 100)
            if not self.destroyed:
                if roll <= 55: return ("обычная", 25)
                elif roll <= 90: return ("редкая", 50)
                else: return ("эпическая", 100)
            else:
                if roll <= 50: return ("редкая", 50)
                elif roll <= 80: return ("эпическая", 100)
                else: return ("легендарная", 200)


# ===============================
# Эффект тряски
# ===============================
transform shake:
    xoffset 0 yoffset 0
    linear 0.02 xoffset -5 yoffset -3
    linear 0.04 xoffset 5 yoffset 3
    linear 0.04 xoffset -4 yoffset -2
    linear 0.03 xoffset 3 yoffset 2
    linear 0.02 xoffset 0 yoffset 0

transform hit_flash:
    alpha 0.7
    linear 0.15 alpha 0.0


# ===============================
# Экран сундука
# ===============================
screen treasure_screen(treasure, info_text="", shake_effect=False, show_flash=False, result_title="", result_lines=None):
    modal True

    if shake_effect:
        timer 0.25 action Return("shake_done")

    # Фон на весь экран
    add "images/bg_treasure_level.png" xysize (config.screen_width, config.screen_height)

    # Центрируем всё содержимое
    fixed:
        xalign 0.5
        yalign 0.5

        # ======================
        # Здоровье сундука над ним
        # ======================
        if treasure.hp > 0:
            text "Здоровье сундука: [treasure.hp]" size 32 color "#ff0" xalign 0.5  yalign 0.4

        # ======================
        # оставшиеся удары
        # ======================
        if treasure.hits_left > 0:
            text "Осталось ударов: [treasure.hits_left]" size 32 color "#ff0" xalign 0.5  yalign 0.45

        # ======================
        # Сундук (с тряской)
        # ======================
        if shake_effect:
            if treasure.destroyed:
                add "images/chest_open.png" at shake xalign 0.5 yalign 0.8
            else:
                add "images/chest_closed.png" at shake xalign 0.5 yalign 0.8
        else:
            if treasure.destroyed:
                add "images/chest_open.png" xalign 0.5 yalign 0.8
            else:
                add "images/chest_closed.png" xalign 0.5 yalign 0.8

        # Всплеск удара
        if show_flash:
            add Solid("#ffffaa") at hit_flash xalign 0.5 yalign 0.8 xsize 80 ysize 80

        # ======================
        # Кнопка "Ударить сундук"
        # ======================
        if not shake_effect and not result_title:
            textbutton "Ударить сундук":
                xalign 0.5
                yalign 0.9
                text_size 32
                action Return("hit")

        # ======================
        # Сообщение о нанесённом уроне
        # ======================
        if info_text:
            text info_text size 28 color "#ff0" xalign 0.5 yalign 0.95

    if result_title:
        add Solid("#00000088")

        frame:
            xalign 0.5
            yalign 0.5
            xsize 680
            padding (36, 30)
            background Solid("#666666F2")

            vbox:
                spacing 16
                xalign 0.5

                text "[result_title]" size 36 color "#ffffff" xalign 0.5

                if result_lines is not None:
                    for result_line in result_lines:
                        text "[result_line]":
                            size 24
                            color "#ffffff"
                            xmaximum 600
                            text_align 0.5
                            xalign 0.5

                textbutton "Ок":
                    xalign 0.5
                    text_size 24
                    action Return("result_ok")



# ===============================
# Старт уровня
# ===============================
label treasure_start:
    $ treasure = Treasure()
    $ last_info = ""  # текст для показа урона
    jump treasure_core


# ===============================
# Основной цикл уровня
# ===============================
label treasure_core:
    call screen treasure_screen(treasure, info_text=last_info, shake_effect=False)
    $ res = _return

    if res == "hit":
        $ dmg = treasure.hit()
        $ last_info = f"Вы нанесли {dmg} урона!"
        # Вызов экрана с тряской при ударе
        call screen treasure_screen(treasure, info_text=last_info, shake_effect=True, show_flash=True)
        
        # Проверка разрушения сундука
        if treasure.destroyed:
            jump treasure_end

        # Проверка, если удары закончились
        if treasure.hits_left <= 0:
            jump treasure_end

        jump treasure_core

    if res == "loot":
        jump treasure_end


# ===============================
# Конец уровня / награда
# ===============================
label treasure_end:
    $ loot_type, gold = treasure.get_loot()
    $ gold_base, gold_bonus, gold_total = sacrifice_add_coins(gold)

    if treasure.destroyed:
        $ treasure_result_title = "Сундук разрушен!"
        $ treasure_result_lines = ["Вы полностью разрушили сундук.", "Вы получили: {} золота ({}).".format(gold_base, loot_type)]
    else:
        $ treasure_result_title = "Добыча получена!"
        $ treasure_result_lines = ["Сундук устоял, но добыча ваша.", "Вы получили: {} золота ({}).".format(gold_base, loot_type)]

    if gold_bonus > 0:
        $ treasure_result_lines.append("Баф удвоения золота сработал: +{} золота. Итого: {}.".format(gold_bonus, gold_total))

    call screen treasure_screen(treasure, info_text=last_info, shake_effect=False, result_title=treasure_result_title, result_lines=treasure_result_lines)

    return


