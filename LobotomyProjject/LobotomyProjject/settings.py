WIDTH, HEIGHT = 1280, 720
fps = 60

player_size = 50
base_speed = 250.0
gravity = 1400.0
jump_power = 650.0
base_stat = 100

query_w, query_h = 960, 400
query_x = WIDTH * 0.15
query_y = HEIGHT * 0.005

questions = [
    {
        "q": "Какой протокол обеспечивает надежную доставку пакетов?",
        "ans1": "TCP",
        "ans2": "UDP",
        "correct": 1,
    },
    {
        "q": "В чем отличие кортежа (tuple) от списка (list) в Python?",
        "ans1": "Он быстрее",
        "ans2": "Он неизменяем",
        "correct": 2,
    },
    {
        "q": "Какая аномалия в Lobotomy Corp требует постоянного контроля времени?",
        "ans1": "Обратные часы",
        "ans2": "Погребение бабочек",
        "correct": 1,
    },
    {
        "q": "Сложность поиска элемента в хэш-таблице в среднем:",
        "ans1": "O(1)",
        "ans2": "O(n)",
        "correct": 1,
    },
]

door_w, door_h = 100, 200
door_y = HEIGHT - door_h

door_rect1 = int(WIDTH * 0.25)
door_rect2 = int(WIDTH * 0.75 - door_w)