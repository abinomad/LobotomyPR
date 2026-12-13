import math
import random
import pygame
from settings import WIDTH, HEIGHT
from player import damage

def create_butterfly():
    return{
        "timer": 15.0,
        "spawn_timer": 0.0,
        "butterflies": []
    }
def spawn_butterfly():
    is_healing = random.random() < 0.25
    size = 24 if is_healing else 20
    spawn_side = random.choice(["top", "right", "left"])

    if spawn_side == "top":
        x = random.randint(50, WIDTH - 50)
        y = -size
        vx = random.uniform(-60, 60)
        vy = random.uniform(-40, 100)
    elif spawn_side == "left":
        x = -size
        y = random.randint(50, HEIGHT - 150)
        vx = random.uniform(40, 100)
        vy = random.uniform(-40, 40)
    else:
        x = WIDTH + size
        y = random.randint(50, HEIGHT - 150)
        vx = random.uniform(-60, 60)
        vy = random.uniform(-40, 40)

    wave_offset = random.uniform(0, math.tau)

    mg_state["butterflies"].append({
        "rect": pygame.Rect(int(x), int(y), size, size),
        "is_healing": is_healing,
        "x": float(x),
        "y": float(y),
        "vx": vx,
        "vy": vy,
        "wave_offset": wave_offset,
    })


def update_butterfly_game(mg_state, player, dt):
    mg_state["timer"] -= dt
    if mg_state["timer"] <= 0:
        return True

    # 2. ТАЙМЕР ПОЯВЛЕНИЯ НОВЫХ БАБОЧЕК
    # Увеличь таймер спавна (mg_state["spawn_timer"]) на dt.
    # Если прошло 0.35 секунды или больше:
    #   - обнули mg_state["spawn_timer"]
    #   - вызови функцию spawn_butterfly(mg_state)
    # TODO: напиши код здесь
    mg_state["spawn_timer"] += dt
    if mg_state["timer"] >= 0.35:
        mg_state["spawn_timer"] = 0
        spawn_butterfly(mg_state)

    # Получаем текущее время в секундах для расчета синусоиды полета
    now = pygame.time.get_ticks() * 0.005

    # 3. ОБРАБОТКА КАЖДОЙ БАБОЧКИ
    # Пройдись циклом по копии списка бабочек: mg_state["butterflies"][:]
    # (копия нужна, чтобы безопасно удалять элементы прямо во время цикла)
    for b in mg_state["butterflies"][:]:
        mg_state["butterflies"].remove(b)
        flutter = math.sin(now + b["wave_offset"]) * 90.0 * dt
        b["x"] += b["vx"] * dt
        b["y"] += b["vy"] * dt
        b["rect"].topLeft = (int(b["x"]), int(b["y"]))


    # 3.1. Движение и покачивание (синусоида)
    # Вычисли смещение по вертикали: wobble = math.sin(now + b["wave_offset"]) * 90.0 * dt
    # Обнови координаты b["x"] (прибавь скорость b["vx"] * dt)
    # Обнови координаты b["y"] (прибавь b["vy"] * dt + wobble)
    # Не забудь обновить позицию прямоугольника: b["rect"].topleft = (int(b["x"]), int(b["y"]))
    # TODO: напиши код здесь

    # 3.2. Проверка столкновения с игроком
    # Проверь, пересекается ли b["rect"] с хитбоксом игрока player["hitbox"] (.colliderect):
    #   - Если бабочка лечебная (b["is_healing"] == True):
    #       восстанови игроку 20 единиц стамины player["sp"] (но не больше 100.0, используй min)
    #   - Иначе (черная бабочка):
    #       нанеси игроку 15 урона через функцию apply_damage(player, 15)
    #   - Удали эту бабочку из списка mg_state["butterflies"].remove(b)
    #   - Перейди к следующей итерации цикла (continue), чтобы не проверять её выход за экран
    # TODO: напиши код здесь

    # 3.3. Удаление бабочек, улетевших за экран
    # Если координата b["y"] > HEIGHT + 60 ИЛИ b["x"] < -80 ИЛИ b["x"] > WIDTH + 80:
    #   удали бабочку из списка mg_state["butterflies"].remove(b)
    # TODO: напиши код здесь

    # Если время еще не вышло, возвращаем False
    return False

