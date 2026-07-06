# ===============================
# Панель статуса с активными бонусами и квестами
# ===============================

init python:
    def status_panel_quest_lines():                 # собирает строки текста про активный квес
        if active_quest is None:
            return ["Квест: нет активного"]

        title = active_quest.get("title", "Активный квест")

        if active_quest.get("failed", False):
            return ["Квест: {}".format(title), "Статус: провален"]

        quest_id = active_quest.get("id")

        if quest_id == "normal_no_damage":
            return [
                "Квест: {}".format(title),
                "Битв без урона: {}".format(active_quest.get("battles_left", 0)),
            ]

        if quest_id == "hard_save_gold":
            target_gold = active_quest.get("target_gold", 0)
            start_gold = target_gold - 100
            collected_gold = max(0, min(100, player_coins - start_gold))
            return [
                "Квест: {}".format(title),
                "Золото: {}/100".format(collected_gold),
            ]

        if quest_id == "impossible_no_damage_location":
            return [
                "Квест: {}".format(title),
                "Цель: без урона до босса",
            ]

        return ["Квест: {}".format(title)]

    def status_panel_bonus_lines():                         # функция собирает строки про активные бонусы и бафы
        lines = []

        if sacrifice_buffs.get("double_gold_levels", 0) > 0:
            lines.append("Баф: x2 золото, уровней: {}".format(sacrifice_buffs["double_gold_levels"]))

        if sacrifice_buffs.get("temp_hearts", 0) > 0:
            lines.append("Бонус: временные сердца: {}".format(sacrifice_buffs["temp_hearts"]))

        if sacrifice_buffs.get("boss_exp_double", False):
            lines.append("Баф: x2 опыт за босса")

        if sacrifice_buffs.get("shop_discount_30", False):
            lines.append("Баф: скидка 30% в магазинах")

        if sacrifice_buffs.get("semiboss_guaranteed_item", False):
            lines.append("Баф: предмет с полу-босса")

        if sacrifice_buffs.get("next_item_rarity_up", False):
            lines.append("Баф: следующая редкость выше")

        if not lines:
            lines.append("Бонусы: нет активных")

        return lines


screen status_panel():      #сам экран, который рисует окошко
    frame:
        xalign 0.01
        yalign 0.02
        xmaximum 390
        padding (12, 10)
        background Solid("#2d2d2dcc")

        vbox:
            spacing 5

            text "Информация" size 19 color "#ffdd66"

            for line in status_panel_quest_lines():
                text "[line]" size 15 color "#ffffff" xmaximum 360

            null height 4

            for line in status_panel_bonus_lines():
                text "[line]" size 15 color "#cfe8ff" xmaximum 360
