import csv  # Импортирует модуль для записи CSV-файлов[cite: 136]
import time  # Импортирует модуль для паузы (sleep) между опросами[cite: 136]
import krpc  # Импортирует клиентскую библиотеку kRPC для связи с KSP[cite: 136]


def record_telemetry(output_csv: str = "telemetry_out.csv", sample_dt: float = 1.0) -> None:  # Функция записи телеметрии в CSV[cite: 136]
    conn = krpc.connect(name="VARCT Telemetry Logger")  # Подключается к серверу kRPC в игре KSP[cite: 136]
    vessel = conn.space_center.active_vessel  # Получает объект текущего активного корабля[cite: 136]
    bodies = conn.space_center.bodies  # Словарь всех небесных тел в игре[cite: 136]
    primary = vessel.orbit.body  # Небесное тело, вокруг которого сейчас летит корабль[cite: 136]

    ut_stream = conn.add_stream(getattr, conn.space_center, "ut")  # Создаёт поток чтения игрового времени UT[cite: 136]
    print(f"Подключено к {vessel.name}. Запись в {output_csv} (Ctrl+C для остановки).")  # Выводит сообщение о начале записи[cite: 136]

    with open(output_csv, mode="w", newline="", encoding="utf-8") as f:  # Открывает CSV-файл на запись[cite: 136]
        writer = csv.writer(f)  # Создаёт объект для записи строк CSV[cite: 136]
        writer.writerow(["ut_s", "phase", "body", "alt_m", "speed_orbit_ms", "mass_t", "kerbin_alt_m"])  # Записывает заголовок таблицы[cite: 136]

        try:  # Блок для перехвата остановки по Ctrl+C[cite: 136]
            while True:  # Бесконечный цикл опроса телеметрии[cite: 136]
                ut = ut_stream()  # Текущее игровое время UT[cite: 136]
                cur_body = vessel.orbit.body  # Текущее небесное тело (может смениться при перелёте)[cite: 136]
                flight_orb = vessel.flight(cur_body.reference_frame)  # Объект полётных данных в системе отсчёта планеты[cite: 136]
                alt_m = int(round(flight_orb.mean_altitude))  # Высота над уровнем моря (округлена до целого)[cite: 136]
                speed_orb = round(flight_orb.speed, 2)  # Скорость корабля (до 2 знаков)[cite: 136]
                mass_t = round(vessel.mass / 1000.0, 3)  # Масса корабля в тоннах (до 3 знаков)[cite: 136]

                prim_body = bodies.get("Earth") or bodies.get("Kerbin") or primary  # Выбирает Землю или Кербин как базовую планету[cite: 136]
                prim_alt = int(round(vessel.flight(prim_body.reference_frame).mean_altitude))  # Высота относительно базовой планеты[cite: 136]

                writer.writerow([round(ut, 2), "FLIGHT", cur_body.name, alt_m, speed_orb, mass_t, prim_alt])  # Записывает строку данных в CSV[cite: 136]
                f.flush()  # Сразу сбрасывает буфер на диск, чтобы данные не потерялись[cite: 136]
                time.sleep(sample_dt)  # Ждёт заданный интервал перед следующим опросом[cite: 136]
        except KeyboardInterrupt:  # Если пользователь нажал Ctrl+C[cite: 136]
            print("Запись телеметрии остановлена.")  # Сообщает об остановке записи[cite: 136]


if __name__ == "__main__":  # Если файл запущен напрямую[cite: 136]
    record_telemetry()  # Вызывает функцию записи телеметрии[cite: 136]