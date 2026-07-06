# ===============================
# Логика карты
# ===============================

init python:
    import random

    level_tooltips = {
        1: "1 Полубосс: составление слов",
        2: "2 Полубосс: сопоставление",
        3: "3 Полубосс: предложение 1",
        4: "4 Полубосс: предложение 2",
        5: "5 Полубосс: перевод",
        6: "6 Бой: составление слов",
        7: "7 Бой: сопоставление",
        8: "8 Бой: предложение 1",
        9: "9 Бой: предложение 2",
        10: "10 Бой: перевод",
        11: "11 Магазин",
        12: "12 Подношение",
        13: "13 Обменник",
        14: "14 Случайное событие",
        15: "15 Сокровище",
        16: "16 Жертвоприношение",
    }

    def get_level_tooltip(level):
        return level_tooltips.get(level, "Уровень {}".format(level))

    # Функция заполнения уровней
    def assign_level_codes(matrix):
        level_types = {
            "semi_boss": ([1, 2, 3, 4, 5], 15, 1, 2),
            "battle": ([6, 7, 8, 9, 10], 30, 2, 5),
            "monetary": ([11, 12, 13], 10, 1, 3),
            "mystery": ([14, 15, 16], 10, 1, 3)
        }

        path_positions = [(i, j) for j in range(len(matrix[0])) for i in range(len(matrix)) if matrix[i][j] == 1]
        random.shuffle(path_positions)

        level_counts = {k: {code: 0 for code in v[0]} for k, v in level_types.items()}
        assigned_matrix = [[0] * len(matrix[0]) for _ in range(len(matrix))]

        prev_type = None
        prev_count = 0

        for i, j in path_positions:
            chosen_type = None

            while not chosen_type:
                type_choices = [k for k, v in level_types.items() if random.randint(1, 100) <= v[1]]
                if not type_choices:
                    type_choices = list(level_types.keys())

                for t in type_choices:
                    if prev_type == t and prev_count >= level_types[t][2]:
                        continue

                    level_code = random.choice(level_types[t][0])
                    if level_counts[t][level_code] < level_types[t][3]:
                        chosen_type = t
                        break

            assigned_matrix[i][j] = level_code
            level_counts[chosen_type][level_code] += 1

            if prev_type == chosen_type:
                prev_count += 1
            else:
                prev_type = chosen_type
                prev_count = 1

        return assigned_matrix

        # Словарь, где ключ - код матрицы, значение - сама матрица
    matrices = {
        1: [
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
            [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
            [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
        ],
        2: [
            [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
            [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
            [1, 0, 1, 0, 1, 0, 1, 0, 1, 0],
            [0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
        ],
        3: [
            [1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
            [1, 1, 0, 1, 1, 0, 1, 0, 0, 1],
            [1, 0, 1, 1, 1, 0, 1, 1, 1, 0],
            [1, 1, 0, 1, 0, 1, 1, 0, 1, 1],
            [1, 0, 1, 0, 1, 1, 1, 1, 1, 1],
        ],
        4: [
            [0, 1, 1, 1, 1, 1, 0, 1, 1, 1],
            [1, 1, 0, 0, 1, 0, 1, 0, 1, 1],
            [1, 1, 1, 0, 1, 1, 1, 1, 1, 0],
            [1, 0, 1, 1, 1, 1, 0, 1, 0, 1],
            [0, 1, 0, 1, 1, 0, 1, 0, 1, 1],
        ],
        5: [
            [0, 1, 1, 0, 1, 1, 0, 1, 0, 1],
            [1, 0, 1, 1, 0, 1, 1, 0, 1, 1],
            [0, 1, 0, 1, 1, 1, 0, 1, 0, 1],
            [0, 1, 1, 0, 0, 1, 1, 0, 0, 1],
            [1, 0, 0, 1, 1, 1, 0, 1, 1, 1],
        ]
    }
    # Выбираем случайную матрицу
    id_matrix = random.choice(list(matrices.keys()))
    path_matrix = matrices[id_matrix]

    # Заполняем матрицу уровнями
    level_matrix = assign_level_codes(path_matrix)
    rows = len(level_matrix)
    cols = max(len(row) for row in level_matrix)

    # Начальная позиция не заданна
    current_position = None
    # Инициализация переменной для отслеживания, была ли нажата кнопка старт
    start_visited = False
    # Инициализация переменной для отслеживания, дошли ли мы до последнего столба матрицы
    itsall = 0


    # Функция получения доступных позиций для передвижения
    def get_available_positions(level_matrix, current_position):
        row, col = current_position
        available_positions = []
        if col + 1 < len(level_matrix[0]):  # Проверяем, можно ли идти вправо
            for r in range(max(0, row - 1), min(len(level_matrix), row + 2)):  # Верхняя, текущая, нижняя строки
                if level_matrix[r][col + 1] != 0:
                    available_positions.append((r, col + 1))
        return available_positions

    available_positions = get_available_positions(level_matrix, current_position) if current_position is not None else []

# Экран с картой
screen map():
    modal True
    zorder 100

    fixed:
        xsize 1280
        ysize 720
        add "images/mapfon.jpg"  # Фон карты

    use button_matrix()
   
# Список посещенных уровней
default visited_positions = []

screen button_matrix():
    default button_size = 120
    default spacing = 150
    default level_tooltip = Tooltip(None)

    fixed:
        xsize 1280
        ysize 720

        $ button_x_offset = 225  
        $ button_y_offset = 150  
        $ button_spacing = 150  
        $ button_yspacing = 175

        # ===== Стрелки от старта к матрице с проверкой существования элементов =====
        # a11
        if len(level_matrix) > 0 and level_matrix[0][0] != 0:
            imagebutton: # a11
                idle "images/lin/arrow_up.png"
                hover "images/lin/arrow_up.png"  
                xalign 0.1
                yalign 0.55
                action NullAction()
        # a12
        if len(level_matrix) > 1 and level_matrix[1][0] != 0:
            imagebutton: # a12
                idle "images/lin/arrow2.png"
                hover "images/lin/arrow2.png"  
                xalign 0.12
                yalign 0.7
                action NullAction()
        # a13
        if len(level_matrix) > 2 and level_matrix[2][0] != 0:
            imagebutton: # a13
                idle "images/lin/arrow3.png"
                hover "images/lin/arrow3.png"  
                xalign 0.12
                yalign 0.8
                action NullAction()
        # a14
        if len(level_matrix) > 3 and level_matrix[3][0] != 0:
            imagebutton: # a14
                idle "images/lin/arrow4.png"
                hover "images/lin/arrow4.png"  
                xalign 0.12
                yalign 0.98
                action NullAction()
        # a15
        if len(level_matrix) > 4 and level_matrix[4][0] != 0:
            imagebutton: # a15
                idle "images/lin/arrow5.png"
                hover "images/lin/arrow5.png"  
                xalign 0.1
                yalign 1.35
                action NullAction()

        # ===== Стрелки от матрицы к боссу с проверкой последнего столбца =====
        $ last_col = len(level_matrix[0]) - 1  # индекс последнего столбца

        # a15
        if len(level_matrix) > 0 and level_matrix[0][last_col] != 0:
            imagebutton: # a15
                idle "images/lin/arrow5.png"
                hover "images/lin/arrow5.png"  
                xalign 1.485
                yalign 0.55
                action NullAction()

        # a25
        if len(level_matrix) > 1 and level_matrix[1][last_col] != 0:
            imagebutton: # a25
                idle "images/lin/arrow4.png"
                hover "images/lin/arrow4.png"  
                xalign 1.45
                yalign 0.7
                action NullAction()

        # a35
        if len(level_matrix) > 2 and level_matrix[2][last_col] != 0:
            imagebutton: # a35
                idle "images/lin/arrow3.png"
                hover "images/lin/arrow3.png"  
                xalign 1.434
                yalign 0.8
                action NullAction()

        # a45
        if len(level_matrix) > 3 and level_matrix[3][last_col] != 0:
            imagebutton: # a45
                idle "images/lin/arrow2.png"
                hover "images/lin/arrow2.png"  
                xalign 1.45
                yalign 0.98
                action NullAction()

        # a55
        if len(level_matrix) > 4 and level_matrix[4][last_col] != 0:
            imagebutton: # a55
                idle "images/lin/arrow_up.png"
                hover "images/lin/arrow_up.png"  
                xalign 1.46
                yalign 1.35
                action NullAction()
        
        # ===== Динамическая генерация прямых стрелок =====
        $ rows, cols = 5, 10
        $ xalign_step = 0.13
        $ yalign_step = 0.25
        $ xalign_start = 0.26
        $ yalign_start = 0.3

        for i in range(rows):
            for j in range(cols - 1):  # после последнего столбца стрелок нет
                if j < len(level_matrix[i])-1 and level_matrix[i][j] != 0 and level_matrix[i][j+1] != 0:
                    $ xalign = xalign_start + j * xalign_step
                    $ yalign = yalign_start + i * yalign_step
                    imagebutton:
                        idle "images/lin/arrow_my.png"
                        hover "images/lin/arrow_my.png"
                        xalign xalign
                        yalign yalign
                        action NullAction()

        # ===== Стрелки вверх (по диагонали) =====
        $ xalign_step1 = 0.125
        $ yalign_step1 = 0.28
        $ xalign_start1 = 0.26
        $ yalign_start1 = 0.42

        for i in range(1, rows):  # начиная со второй строки
            for j in range(cols - 1):  # после последнего столбца стрелок нет
                if j+1 < len(level_matrix[i-1]) and j < len(level_matrix[i]):
                    if level_matrix[i][j] != 0 and level_matrix[i-1][j+1] != 0:
                        $ xalign = xalign_start1 + j * xalign_step1
                        $ yalign = yalign_start1 + (i-1) * yalign_step1
                        imagebutton:
                            idle "images/lin/arrow_myup.png"
                            hover "images/lin/arrow_myup.png"
                            xalign xalign
                            yalign yalign
                            action NullAction()

        # ===== Стрелки вниз (по диагонали) =====
        $ xalign_step2 = 0.124
        $ yalign_step2 = 0.28
        $ xalign_start2 = 0.263
        $ yalign_start2 = 0.39

        for i in range(rows - 1):  # до предпоследней строки
            for j in range(cols - 1):  # после последнего столбца стрелок нет
                if j+1 < len(level_matrix[i+1]) and j < len(level_matrix[i]):
                    if level_matrix[i][j] != 0 and level_matrix[i+1][j+1] != 0:
                        $ xalign = xalign_start2 + j * xalign_step2
                        $ yalign = yalign_start2 + i * yalign_step2
                        imagebutton:
                            idle "images/lin/arrow_mydown.png"
                            hover "images/lin/arrow_mydown.png"
                            xalign xalign
                            yalign yalign
                            action NullAction()


        # Если start_visited False, то делаем все кнопки неактивными
        if not start_visited:

            $ available_positions = []  # Все кнопки неактивны
        else:
            # Если start_visited True, продолжаем работу с матрицей 
            $ available_positions = get_available_positions(level_matrix, current_position) if current_position is not None else []

        # Отображение кнопок
        for row_idx, row in enumerate(level_matrix):
            for col_idx, level in enumerate(row):
                if level != 0:
                    # Если start_visited False, все кнопки будут неактивными
                    if not start_visited:
                        $ is_available = False
                    else:
                        # Разрешаем выбрать любую клетку в первом столбце
                        if col_idx == 0 and current_position is None:  # Если это первый столбец и текущее положение еще не выбрано
                            $ is_available = True
                        else:
                            $ is_available = (row_idx, col_idx) in available_positions or (row_idx, col_idx) == current_position
                    
                    # Проверяем, был ли уровень уже посещен
                    $ is_visited = (row_idx, col_idx) in visited_positions

                    # Если уровень посещен, он не доступен для повторного входа
                    if is_visited:
                        $ is_available = False  # Уровень уже посещен, значит кнопка не доступна
                    
                    # Выбираем изображение в зависимости от состояния
                    if is_visited:
                        $ button_image = f"images/batton/level_{level}_on.png"
                    elif is_available:
                        $ button_image = f"images/batton/level_{level}.png"
                    else:
                        $ button_image = f"images/batton/level_{level}_off.png"
                    # Определяем hover-изображение
                    $ hover_image = f"images/batton/level_{level}_hover.png" if is_available else button_image
                    
                    # Определяем действие кнопки
                    if is_available:
                        # Если это первый столбец и текущее положение еще не выбрано, выбираем начальную позицию
                        if col_idx == 0 and current_position is None:
                            $ button_action = [SetVariable("current_position", (row_idx, col_idx)), 
                                            SetVariable("visited_positions", visited_positions + [(row_idx, col_idx)]), 
                                            Hide("map"), 
                                            Jump(f"level_{level}")]
                        else:
                            $ button_action = [SetVariable("current_position", (row_idx, col_idx)), 
                                            SetVariable("visited_positions", visited_positions + [(row_idx, col_idx)]), 
                                            If(col_idx == len(level_matrix[0]) - 1, SetVariable("itsall", 1)),  # Если последний столбец, устанавливаем itsall=1
                                            Hide("map"), 
                                            Jump(f"level_{level}")]
                    else:
                        $ button_action = NullAction()

                    $ button_x = button_x_offset + col_idx * button_spacing
                    $ button_y = button_y_offset + row_idx * button_yspacing

                    imagebutton:
                        idle button_image
                        hover hover_image
                        at Transform(zoom=0.26)
                        xpos button_x
                        ypos button_y
                        hovered level_tooltip.Action((get_level_tooltip(level), button_x, button_y))
                        unhovered level_tooltip.Action(None)
                        action button_action

        if level_tooltip.value is not None:
            $ tooltip_text, tooltip_x, tooltip_y = level_tooltip.value
            frame:
                xpos tooltip_x
                ypos tooltip_y + 135
                xmaximum 260
                padding (12, 8)
                background Solid("#666666DD")

                text "[tooltip_text]":
                    size 11
                    color "#ffffff"

        # кнопка (старт)
        if start_visited==False:
            imagebutton:
                idle "images/batton/start.png"
                hover "images/batton/start_hover.png"
                at Transform(zoom=0.26)
                xpos 25  
                yalign 0.85
                action [
                    Hide("map"),
                    Jump("start1")  # Переход к label start1
                ]
        else:
            imagebutton:
                idle "images/batton/start_on.png"
                hover "images/batton/start_on.png"
                at Transform(zoom=0.26)
                xpos 25  
                yalign 0.85
                action NullAction()

        # Правая кнопка (босс)
        if itsall==0 :
            imagebutton:
                idle "images/batton/boss_off.png"
                hover "images/batton/boss_off.png"
                at Transform(zoom=0.28)  
                xpos 1750  
                yalign 0.85
                action NullAction()
        elif itsall==1:
            imagebutton:
                idle "images/batton/boss.png"
                hover "images/batton/boss_hover.png"
                at Transform(zoom=0.28)  
                xpos 1750  
                yalign 0.85
                action [
                    Hide("map"),
                    Jump("boss")
                ]
        elif itsall==2:
            imagebutton:
                idle "images/batton/boss_on.png"
                hover "images/batton/boss_on.png"
                at Transform(zoom=0.15)  
                xpos 1770  
                yalign 0.85
                action NullAction()
                  
            frame:
                padding (20, 20)
                xsize 1000  
                ysize 400  
                background Transform("images/svitok.png", xsize=1000, ysize=400)  # Масштабирование фоновой картинки под фрейм
                xalign 1.65  
                yalign 0.99  

                imagebutton:
                    idle "images/strel.png"
                    hover "images/strel1.png"
                    at Transform(zoom=1/5)  
                    xalign 0.5
                    yalign 0.9
                    action [
                            Hide("map"),
                            Jump("prodolzenie")
                        ]

            
      
