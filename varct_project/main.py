from pathlib import Path  # Импортирует Path для удобной и кроссплатформенной работы с путями[cite: 135]
from calc import hyperbolic_flyby, run_simulation  # Импортирует функции расчёта облёта и симуляции[cite: 135]
from utilities import load_config, load_telemetry, build_error_table, save_gost_plots, save_extra_ascent_plots  # Импортирует вспомогательные функции[cite: 135]


def main() -> None:  # Главная точка входа программы[cite: 135]
    base_dir = Path(__file__).resolve().parent  # Папка, в которой лежит сам файл main.py[cite: 135]
    cfg = load_config(str(base_dir / "config.json"))  # Загружает конфигурацию из config.json[cite: 135]
    body_cfg = cfg["bodies"][cfg["mode"]]  # Получает параметры выбранной системы тел (stock_kerbin или rss_earth)[cite: 135]

    print(f"Режим: {cfg['mode']} ({body_cfg['primary_name']} — {body_cfg['secondary_name']})")  # Выводит текущий режим[cite: 135]
    df = load_telemetry(str(base_dir / cfg["telemetry_csv"]))  # Загружает полную телеметрию из CSV[cite: 135]
    df_ascent = df[df["t_s"] <= 130.0].copy().reset_index(drop=True)  # Вырезает участок выведения до 130 с и сбрасывает индексы[cite: 135]

    print("Запуск численной симуляции RK4 (участок выведения 0–130 с)...")  # Информационное сообщение[cite: 135]
    sim = run_simulation(  # Запускает численное моделирование RK4[cite: 135]
        cfg,  # Передаёт конфиг[cite: 135]
        sim_duration_s=float(df_ascent["t_s"].iloc[-1]),  # Длительность симуляции = последняя отметка времени KSP[cite: 135]
        init_alt_m=float(df_ascent["alt_m"].iloc[0]),  # Начальная высота из первой строки телеметрии[cite: 135]
        init_mass_t=float(df_ascent["mass_t"].iloc[0]),  # Начальная масса из первой строки телеметрии[cite: 135]
    )  # Конец вызова run_simulation[cite: 135]

    print("\n--- Потери при выведении (по расчётной модели) ---")  # Заголовок блока потерь[cite: 135]
    print(f"Гравитационные потери Δv_грав: {sim['dv_grav_loss']:.2f} м/с")  # Выводит гравитационные потери[cite: 135]
    print(f"Аэродинамические потери Δv_аэро: {sim['dv_aero_loss']:.2f} м/с")  # Выводит аэродинамические потери[cite: 135]

    # Расчёт гиперболического отклонения по данным пролёта из KSP  # Комментарий[cite: 135]
    sec_df = df[df["body"] == body_cfg["secondary_name"]]  # Фильтрует строки, где аппарат находится у спутника (Муны/Луны)[cite: 135]
    if not sec_df.empty:  # Если в телеметрии есть пролёт мимо спутника[cite: 135]
        rp_ksp = float(sec_df["alt_m"].min()) + body_cfg["r_secondary"]  # Радиус перицентра = мин. высота + радиус спутника[cite: 135]
        v_inf_ksp = float(sec_df["speed_orbit_ms"].min())  # Оценка скорости на бесконечности по минимуму скорости[cite: 135]
        e_hyp, delta_deg = hyperbolic_flyby(rp_ksp, v_inf_ksp, body_cfg["mu_secondary"])  # Вычисляет эксцентриситет и угол отклонения[cite: 135]
        print(f"\nГиперболический пролёт ({body_cfg['secondary_name']}): e = {e_hyp:.3f}, угол отклонения δ = {delta_deg:.2f}°")  # Выводит результат[cite: 135]

    print("\n--- Сводная таблица сравнения (участок 0–130 с) ---")  # Заголовок таблицы сравнения[cite: 135]
    err_df = build_error_table(sim, df_ascent)  # Формирует таблицу сравнения расчёта и KSP[cite: 135]
    print(err_df.to_string(index=False))  # Печатает таблицу в консоль без индексов[cite: 135]
    err_df.to_csv(base_dir / "error_summary.csv", index=False, encoding="utf-8-sig")  # Сохраняет таблицу в CSV (utf-8-sig для Excel)[cite: 135]

    out_dir = str(base_dir / cfg["output_dir"])  # Путь к папке для сохранения графиков[cite: 135]
    save_gost_plots(sim, df_ascent, out_dir)  # Строит и сохраняет графики 1–4[cite: 135]
    save_extra_ascent_plots(sim, df_ascent, out_dir)  # Строит и сохраняет графики 5–8[cite: 135]
    print(f"\nГрафики по ГОСТ 7.32-2017 сохранены в папку '{cfg['output_dir']}/'.")  # Сообщение о сохранении графиков[cite: 135]
    print("Таблица погрешностей сохранена в 'error_summary.csv'.")  # Сообщение о сохранении таблицы[cite: 135]


if __name__ == "__main__":  # Если main.py запущен напрямую[cite: 135]
    main()  # Запускает главную функцию[cite: 135]