## Функции
##===========================
transform anim:



    linear 0.1 zoom 1.1
    pause 0.1
    linear 0.1 zoom 1.0
    pause 0.1
    linear 0.1 zoom 1.1
    pause 0.1
    linear 0.1 zoom 1.0
    pause 0.1
    linear 0.1 zoom 1.1
    pause 0.1
    linear 0.1 zoom 1.0
    pause 0.1

init python:
    error = False

    # Ширина кнопки
    bt_w = 300
    # Высота кнопки
    bt_h = 80

    # Количество слов в игре
    cnt_bt = 5

    # Количество слов в словаре
    cnt_slov = 0

    i_sl = 0
    i_pr = 0

    blok_sl = False
    blok_pr = False

    # Рабочий список
    Work_List_sl = [] # Рабочий список слов
    Work_List_tr = [] # Рабочий список переводов

    # Выборный список
    Case_List = []

    # Статусы кнопок
    sl_stat = []
    pr_stat = []

    # Стили кнопок
    sl_style = []
    pr_style = []

    StyleList = ["Blue_", "Oran_", "Green_", "Red_"]

    inf_ = ""

    cnt_part = 0
    cnt_step = 0

    import random

## Создает глобальный индексный список для всего словаря.
## Используется в глобальном автоматическом режиме.
    def Create_ind(cn_):
        mass_1 = []

        for iiii in range(cn_):
            mass_1.append(iiii)
        return mass_1

## Создает обнуленный список.
    def Create_ClearList(cn_):
        mass_1 = []

        for iiii in range(cn_):
            mass_1.append(0)
        return mass_1


## Создает локальный рабочий список.
## cn_ - количесво слов в списке, а значит в раунде.
## mass_2 - источник
## Если cn_ = 0 значит количество слов равно длине списка mass_2
    def Create_Work_List(mass_2, cn_):

        if cn_ == 0:
            _cnt_ = len(mass_2)
        else:
            _cnt_ =  cn_

        mass_3 = []

        for iiii in range(_cnt_):
            mass_3.append(mass_2[iiii])
        return mass_3


## Перемешивание спискa
## _k_ - количество полных перeмешиваний.
    def Mix_(_k_ , mass_):

       # Защита от "дурака"
        if _k_ == 0:
           _k_ = 1

        if _k_ > 8:
           _k_ = 8
        #------------------
        random.seed()
        _cnt_ = len(mass_)
        mass_1 = mass_
        for iiii in range(_k_):
            for iiii in range(_cnt_):
                nk_ = random.randint(0, _cnt_-1)
                r1 = mass_1[iiii]
                mass_1[iiii] = mass_1[nk_]
                mass_1[nk_] = r1
        return mass_1

    # Если значения из двух списков на одном индексе совпадают,
    # возвращается ошибка
    def corr(mass_1, mass_2):
        cc = 0
        cnt_ = len(mass_1)

        for iiii in range(cnt_):

            if mass_1[iiii] == mass_2[iiii]:
                cc = 1
                break

        return cc

    # mod_ = 0 - глобальный автоматичесмкий режим.
    # mod_ = 1 - локальный автоматичесмкий режим.
    # mod_ = 2 - ручной режим.

label Create_Part(mod_, s_mod_):
    if mod_ == 0:

        # Статусы кнопок
        $ sl_stat = Create_ClearList(cnt_bt)
        $ pr_stat = Create_ClearList(cnt_bt)

        # Стили кнопок
        $ sl_style = Create_ClearList(cnt_bt)
        $ pr_style = Create_ClearList(cnt_bt)

        $ Case_List = Create_ind(cnt_slov)
        $ Case_List = Mix_(8, Case_List)

        $ Work_List_sl = Create_Work_List(Case_List, cnt_bt)
        $ Work_List_sl = Mix_(2, Work_List_sl)

        $ Work_List_pr = Create_Work_List(Case_List, cnt_bt)

    label correct:
        $ Work_List_pr = Mix_(4, Work_List_pr)
        if corr(Work_List_pr, Work_List_sl) == 1:
            jump correct

return

label Povtor:
    # Статусы кнопок
    $ sl_stat = Create_ClearList(cnt_bt)
    $ pr_stat = Create_ClearList(cnt_bt)

    # Стили кнопок
    $ sl_style = Create_ClearList(cnt_bt)
    $ pr_style = Create_ClearList(cnt_bt)

    $ Work_List_sl = Mix_(2, Work_List_sl)

    label correct_2:
        $ Work_List_pr = Mix_(4, Work_List_pr)
        if corr(Work_List_pr, Work_List_sl) == 1:
            jump correct_2

    $ inf_ = "{size=40}{color=#0f0}{b}" + "Партия " + str(Part_)
return


## Экраны
##==============
style Blue_:
    color "#00f"
    hover_color "#ff0"
    #font "fonts/Alanesiana Regular.ttf"
    size 20
    xalign 0.5
    yalign 0.5

style Green_:
    color "#0f0"
    hover_color "#0f0"
    #font "fonts/Alanesiana Regular.ttf"
    size 20
    xalign 0.5
    yalign 0.5

style Red_:
    color "#f00"
    hover_color "#f00"
    #font "fonts/Alanesiana Regular.ttf"
    size 20
    xalign 0.5
    yalign 0.5

style Oran_:
    color "#ffaaaa"
    hover_color "#ffaaaa"
    #font "fonts/Alanesiana Regular.ttf"
    size 20
    xalign 0.5
    yalign 0.5



screen inf_:
    #textbutton "[mass_bt]"
    textbutton ""


screen GameSpace:

    # ширина фрейма
    $ w_frm = (bt_w + 100) * 2
    frame:
        background None
        xsize w_frm
        ysize (bt_h + 10) * cnt_bt + 150
        xalign 0.5
        yalign 0.5
        xpadding 0

        for ii in range(cnt_bt):

            # Слово
            $ sl_ = slov_1[Work_List_sl[ii]][1]
            # Перевод
            $ pr_ = slov_1[Work_List_pr[ii]][2]


            textbutton sl_:
                if sl_style[ii] == 3:
                    at anim

                background "images/words_game/b1_1.png"
                text_style StyleList[sl_style[ii]]
                xsize bt_w
                ysize bt_h
                xpos int(bt_w/2)
                ypos ii * (bt_h + 10) + 150
                xanchor 0.5
                yanchor 0.5
                # action None
                #action Return(0)
                if blok_sl or (sl_stat[ii] == 1):
                    pass
                    #action NullAction()
                else:
                    action Return(100 + ii)

            textbutton pr_:
                if pr_style[ii] == 3:
                    at anim
                background "images/words_game/b1_1.png"
                text_style StyleList[pr_style[ii]]
                xsize bt_w
                ysize bt_h
                xpos w_frm - bt_w + int(bt_w/2)
                ypos ii * (bt_h + 10) + 150
                xanchor 0.5
                yanchor 0.5
                if blok_pr or (pr_stat[ii] == 1):
                    pass
                    #action NullAction()
                else:
                    action Return(200 + ii)
                #action None
                #action Return(0)


        textbutton inf_:
            text_xalign 0.5
            text_yalign 0.0
            background None
            xsize w_frm
            ysize 50
            xalign 0.5
            yalign 0.0
                #action NullAction()




    if error:
        timer 1.5 action Return(999)
