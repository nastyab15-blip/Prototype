# ===============================
# Уровень 14: случайный уровень. Выбирает любой уровень 1-16, кроме 14, и перекидывает игрока туда
# ===============================

init python:
    RANDOM_LEVEL_CHOICES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16]

    def choose_random_level_code():
        return renpy.random.choice(RANDOM_LEVEL_CHOICES)


screen random_level_screen(chosen_level):
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        padding (35, 30)
        background Solid("#666666DD")

        vbox:
            spacing 14
            xalign 0.5

            text "?" size 72 color "#ffffff" xalign 0.5
            text "Случайный уровень" size 34 color "#ffffff" xalign 0.5
            text "Выпал код [chosen_level]" size 26 color "#ffffff" xalign 0.5

    timer 1.0 action Return()


label random_start:
    $ random_level_code = choose_random_level_code()
    call screen random_level_screen(random_level_code)
    jump expression "level_{}".format(random_level_code)
