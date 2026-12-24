from dataclasses import dataclass  # Импортирует декоратор dataclass[cite: 143]


@dataclass  # Делает Parachute дата-классом[cite: 143]
class Parachute:  # Класс, описывающий парашютную систему[cite: 143]
    deploy_alt_m: float  # Высота раскрытия парашюта, м[cite: 143]
    cd_deployed: float  # Коэффициент аэродинамического сопротивления раскрытого парашюта[cite: 143]
    area_deployed: float  # Площадь раскрытого парашюта, м²[cite: 143]
    deployed: bool = False  # Флаг состояния: раскрыт ли парашют (по умолчанию False)[cite: 143]

    def check_deploy(self, alt_m: float, descending: bool) -> bool:  # Метод проверки условия раскрытия парашюта[cite: 143]
        if descending and alt_m <= self.deploy_alt_m:  # Если аппарат снижается и высота не выше высоты раскрытия[cite: 143]
            self.deployed = True  # Переводит флаг в состояние «раскрыт»[cite: 143]
        return self.deployed  # Возвращает текущее состояние парашюта[cite: 143]