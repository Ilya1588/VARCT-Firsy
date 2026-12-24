from dataclasses import dataclass  # Импортирует декоратор dataclass для автоматической генерации __init__, __repr__ и др.[cite: 142]


@dataclass  # Делает класс Engine дата-классом с автоматическим конструктором по полям ниже[cite: 142]
class Engine:  # Объявляется класс, описывающий ракетный двигатель[cite: 142]
    name: str  # Название двигателя (строка)[cite: 142]
    count: int  # Количество одинаковых двигателей (целое число)[cite: 142]
    thrust_vac: float  # Тяга одного двигателя в вакууме, Н (вещественное число)[cite: 142]
    thrust_sl: float  # Тяга одного двигателя на уровне моря, Н[cite: 142]
    isp_vac: float  # Удельный импульс в вакууме, с[cite: 142]
    isp_sl: float  # Удельный импульс на уровне моря, с[cite: 142]
    g0: float = 9.80665  # Стандартное ускорение свободного падения, м/с² (по умолчанию 9.80665)[cite: 142]

    def get_thrust_and_isp(self, atm_ratio: float) -> tuple[float, float]:  # Метод расчёта тяги и Isp по доле атмосферы[cite: 142]
        """atm_ratio: 1.0 у поверхности, 0.0 в вакууме."""  # Документация параметра atm_ratio[cite: 142]
        k = max(0.0, min(1.0, atm_ratio))  # Ограничивает коэффициент k в диапазоне от 0.0 до 1.0[cite: 142]
        thrust = self.count * (self.thrust_vac + (self.thrust_sl - self.thrust_vac) * k)  # Линейная интерполяция суммарной тяги[cite: 142]
        isp = self.isp_vac + (self.isp_sl - self.isp_vac) * k  # Линейная интерполяция удельного импульса[cite: 142]
        return thrust, isp  # Возвращает кортеж (тяга, удельный импульс)[cite: 142]

    def mass_flow_rate(self, atm_ratio: float, throttle: float = 1.0) -> float:  # Метод расчёта массового расхода топлива (кг/с)[cite: 142]
        thrust, isp = self.get_thrust_and_isp(atm_ratio)  # Получает текущие тягу и Isp для заданной плотности атмосферы[cite: 142]
        if isp <= 0.0 or throttle <= 0.0:  # Если удельный импульс или тяга (дроссель) не положительны[cite: 142]
            return 0.0  # Возвращает нулевой расход топлива[cite: 142]
        return (thrust * throttle) / (isp * self.g0)  # Вычисляет расход по формуле m_dot = F / (Isp * g0)[cite: 142]
    