from dataclasses import dataclass, field  # Импортирует dataclass и field (для значений по умолчанию изменяемых типов)[cite: 144]
from .engine import Engine  # Импортирует класс Engine из соседнего модуля[cite: 144]


@dataclass  # Делает Stage дата-классом[cite: 144]
class Stage:  # Класс, описывающий ступень ракеты[cite: 144]
    name: str  # Название ступени[cite: 144]
    dry_mass: float  # Сухая масса ступени (без топлива), кг[cite: 144]
    fuel_mass: float  # Текущая масса топлива в ступени, кг[cite: 144]
    cd: float  # Коэффициент аэродинамического сопротивления ступени[cite: 144]
    area: float  # Характерная площадь поперечного сечения ступени, м²[cite: 144]
    engines: list[Engine] = field(default_factory=list)  # Список двигателей на ступени (по умолчанию пустой список)[cite: 144]
    detached: bool = False  # Флаг, отделена ли ступень (по умолчанию False)[cite: 144]

    @property  # Декоратор свойства: обращение как к атрибуту stage.mass[cite: 144]
    def mass(self) -> float:  # Вычисляет текущую полную массу ступени[cite: 144]
        return 0.0 if self.detached else (self.dry_mass + max(0.0, self.fuel_mass))  # 0 если отделена, иначе сухая масса + топливо[cite: 144]

    def has_fuel(self) -> bool:  # Проверяет, есть ли ещё топливо и двигатели для работы[cite: 144]
        return (not self.detached) and self.fuel_mass > 1e-6 and len(self.engines) > 0  # Не отделена, топлива > 10^-6, есть двигатели[cite: 144]

    def thrust_and_mdot(self, atm_ratio: float, throttle: float = 1.0) -> tuple[float, float]:  # Суммарная тяга и расход ступени[cite: 144]
        if not self.has_fuel() or throttle <= 0.0:  # Если нет топлива/двигателей или тяга нулевая[cite: 144]
            return 0.0, 0.0  # Возвращает (0, 0)[cite: 144]
        total_thrust = 0.0  # Аккумулятор суммарной тяги[cite: 144]
        total_mdot = 0.0  # Аккумулятор суммарного расхода топлива[cite: 144]
        for eng in self.engines:  # Перебирает все двигатели на ступени[cite: 144]
            t_eng, _ = eng.get_thrust_and_isp(atm_ratio)  # Получает тягу текущего двигателя (Isp здесь не нужен)[cite: 144]
            total_thrust += t_eng * throttle  # Прибавляет тягу с учётом уровня дросселя[cite: 144]
            total_mdot += eng.mass_flow_rate(atm_ratio, throttle)  # Прибавляет массовый расход текущего двигателя[cite: 144]
        return total_thrust, total_mdot  # Возвращает суммарную тягу и суммарный расход[cite: 144]

    def burn(self, dm: float) -> None:  # Метод сжигания заданной массы топлива dm[cite: 144]
        self.fuel_mass = max(0.0, self.fuel_mass - dm)  # Уменьшает массу топлива, не допуская отрицательных значений[cite: 144]

    def detach(self) -> None:  # Метод отделения ступени[cite: 144]
        self.detached = True  # Помечает ступень как отделённую[cite: 144]