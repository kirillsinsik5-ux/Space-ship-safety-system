class SpaceSection:
    def __init__(self, name, oxygen, temperature, access_code):
        self.name = name
        self.__oxygen_level = oxygen
        self.__temperature = temperature
        self.__access_code = str(access_code)
        self.__captain_password = "admin123"
        self.__pressure = 1.0  # Добавляем давление (норма = 1.0 атм)
    
    # Геттеры (строковые)
    def get_oxygen(self):
        return f"Уровень кислорода в {self.name}: {self.__oxygen_level}%"
    
    def get_temperature(self):
        return f"Температура в {self.name}: {self.__temperature}°C"
    
    def get_pressure(self):
        return f"Давление в {self.name}: {self.__pressure} атмосфер"
    
    def get_access_code(self, password):
        if password == self.__captain_password:
            return f"Код доступа к {self.name}: {self.__access_code}"
        else:
            return "🔑 Доступ запрещен! Неверный пароль капитана!"
    
    # Геттеры для числовых значений (для автоматической проверки)
    def get_oxygen_value(self):
        return self.__oxygen_level
    
    def get_temperature_value(self):
        return self.__temperature
    
    def get_pressure_value(self):
        return self.__pressure
    
    # Сеттеры
    def set_oxygen(self, level):
        if 0 <= level <= 100:
            self.__oxygen_level = level
            print(f"✅ Уровень кислорода в {self.name} изменен на {level}%")
        else:
            print("❌ Ошибка! Уровень кислорода должен быть от 0 до 100")
    
    def set_temperature(self, temp):
        if -50 <= temp <= 50:
            self.__temperature = temp
            print(f"✅ Температура в {self.name} изменена на {temp}°C")
        else:
            print("❌ Ошибка! Температура должна быть от -50 до +50")
    
    def set_pressure(self, pressure):
        if 0.2 <= pressure <= 3.0:  # Диапазон давления от 0.2 до 3.0 атм
            self.__pressure = pressure
            print(f"✅ Давление в {self.name} изменено на {pressure} атм")
        else:
            print("❌ Ошибка! Давление должно быть от 0.2 до 3.0 атмосфер")
    
    def set_access_code(self, old_code, new_code):
        if str(old_code) == self.__access_code:
            if len(str(new_code)) == 4 and str(new_code).isdigit():
                self.__access_code = str(new_code)
                print(f"✔ Код доступа к {self.name} успешно изменен")
            else:
                print("✖ Новый код должен состоять из 4 цифр!")
        else:
            print("✖ Неверный текущий код доступа!")
    
    def emergency_report(self, password):
        if password == self.__captain_password:
            print("\n" + "="*40)
            print(f"🟢 АВАРИЙНЫЙ ОТЧЕТ: {self.name}")
            print(f"Кислород: {self.__oxygen_level}%")
            print(f"Температура: {self.__temperature}°C")
            print(f"Давление: {self.__pressure} атм")
            print(f"Код доступа: {self.__access_code}")
            print("="*40)
        else:
            print("❌ Только капитан может просматривать аварийные отчеты!")


# Бонус: класс космического корабля
class Spaceship:
    def __init__(self):
        # Создаем три отсека
        self.sections = [
            SpaceSection("Жилой отсек", 75, 22, "1234"),
            SpaceSection("Двигательный отсек", 85, 150, "5678"),  # Температура выше нормы!
            SpaceSection("Научный отсек", 70, 18, "9012")
        ]
    
    def check_all_systems(self):
        print("\n" + "="*50)
        print("🚀 ПРОВЕРКА ВСЕХ СИСТЕМ КОРАБЛЯ")
        print("="*50)
        for section in self.sections:
            print(section.get_oxygen())
            print(section.get_temperature())
            print(section.get_pressure())
            print("-"*30)
    
    def auto_check_systems(self):
        print("\n" + "="*50)
        print("🤖 АВТОМАТИЧЕСКАЯ ПРОВЕРКА СИСТЕМ")
        print("="*50)
        
        issues = []
        
        for section in self.sections:
            print(f"\nПроверка {section.name}:")
            
            # Проверка кислорода
            oxygen = section.get_oxygen_value()
            if oxygen < 20:
                issues.append(f"{section.name}: КРИТИЧЕСКИ НИЗКИЙ КИСЛОРОД ({oxygen}%)")
                print(f"  ❌ Кислород: {oxygen}% - КРИТИЧЕСКИ НИЗКИЙ!")
            elif oxygen < 50:
                issues.append(f"{section.name}: Низкий уровень кислорода ({oxygen}%)")
                print(f"  ⚠️ Кислород: {oxygen}% - Низкий уровень")
            else:
                print(f"  ✅ Кислород: {oxygen}% - Норма")
            
            # Проверка температуры
            temp = section.get_temperature_value()
            if temp < -40 or temp > 40:
                issues.append(f"{section.name}: КРИТИЧЕСКАЯ ТЕМПЕРАТУРА ({temp}°C)")
                print(f"  ❌ Температура: {temp}°C - КРИТИЧЕСКАЯ!")
            elif temp < -20 or temp > 30:
                issues.append(f"{section.name}: Отклонение температуры ({temp}°C)")
                print(f"  ⚠️ Температура: {temp}°C - Отклонение от нормы")
            else:
                print(f"  ✅ Температура: {temp}°C - Норма")
            
            # Проверка давления
            pressure = section.get_pressure_value()
            if pressure < 0.5 or pressure > 2.0:
                issues.append(f"{section.name}: КРИТИЧЕСКОЕ ДАВЛЕНИЕ ({pressure} атм)")
                print(f"  ❌ Давление: {pressure} атм - КРИТИЧЕСКОЕ!")
            elif pressure < 0.8 or pressure > 1.5:
                issues.append(f"{section.name}: Отклонение давления ({pressure} атм)")
                print(f"  ⚠️ Давление: {pressure} атм - Отклонение от нормы")
            else:
                print(f"  ✅ Давление: {pressure} атм - Норма")
        
        print("\n" + "="*50)
        if issues:
            print("⚠️ ОБНАРУЖЕНЫ ПРОБЛЕМЫ:")
            for issue in issues:
                print(f"  • {issue}")
        else:
            print("✅ ВСЕ СИСТЕМЫ В НОРМЕ!")
        print("="*50)


# Диалоговая система
def interactive_mode():
    print("🚀 ЗАПУСК ДИАЛОГОВОЙ СИСТЕМЫ УПРАВЛЕНИЯ КОСМИЧЕСКИМ КОРАБЛЕМ")
    print("="*60)
    
    # Создаем корабль
    ship = Spaceship()
    
    while True:
        print("\n" + "="*50)
        print("ГЛАВНОЕ МЕНЮ")
        print("="*50)
        print("1. 📊 Проверить все системы (базовая проверка)")
        print("2. 🤖 Автоматическая проверка с диагностикой")
        print("3. 🔧 Изменить параметры отсека")
        print("4. 📋 Аварийный отчет (требуется пароль капитана)")
        print("5. 🚪 Выход")
        
        choice = input("\nВыберите действие (1-5): ")
        
        if choice == "1":
            ship.check_all_systems()
            
        elif choice == "2":
            ship.auto_check_systems()
            
        elif choice == "3":
            print("\n📌 ДОСТУПНЫЕ ОТСЕКИ:")
            for i, section in enumerate(ship.sections, 1):
                print(f"{i}. {section.name}")
            
            try:
                sec_choice = int(input("\nВыберите номер отсека (1-3): ")) - 1
                if 0 <= sec_choice < len(ship.sections):
                    section = ship.sections[sec_choice]
                    
                    print(f"\n🛠️ РАБОТА С ОТСЕКОМ: {section.name}")
                    print("="*40)
                    print("Какой параметр изменить?")
                    print("1. Кислород (0-100%)")
                    print("2. Температура (-50 до +50°C)")
                    print("3. Давление (0.2-3.0 атм)")
                    print("4. Код доступа (4 цифры)")
                    
                    param_choice = input("Ваш выбор (1-4): ")
                    
                    if param_choice == "1":
                        try:
                            value = float(input("Введите новый уровень кислорода (0-100): "))
                            section.set_oxygen(value)
                        except ValueError:
                            print("❌ Ошибка! Введите число")
                    
                    elif param_choice == "2":
                        try:
                            value = float(input("Введите новую температуру (-50 до +50): "))
                            section.set_temperature(value)
                        except ValueError:
                            print("❌ Ошибка! Введите число")
                    
                    elif param_choice == "3":
                        try:
                            value = float(input("Введите новое давление (0.2-3.0 атм): "))
                            section.set_pressure(value)
                        except ValueError:
                            print("❌ Ошибка! Введите число")
                    
                    elif param_choice == "4":
                        old_code = input("Введите старый код доступа: ")
                        new_code = input("Введите новый код доступа (4 цифры): ")
                        section.set_access_code(old_code, new_code)
                    
                    else:
                        print("❌ Неверный выбор параметра!")
                    
                else:
                    print("❌ Неверный номер отсека!")
            except ValueError:
                print("❌ Ошибка! Введите число")
        
        elif choice == "4":
            password = input("🔑 Введите пароль капитана: ")
            print("\n" + "="*50)
            print("📋 АВАРИЙНЫЕ ОТЧЕТЫ ПО ВСЕМ ОТСЕКАМ")
            print("="*50)
            for section in ship.sections:
                section.emergency_report(password)
        
        elif choice == "5":
            print("\n👋 Выход из системы управления. До свидания, капитан!")
            print("Корабль 'Питон-1' остаётся на вахте.")
            break
        
        else:
            print("❌ Неверный выбор! Пожалуйста, выберите 1-5.")
        
        input("\nНажмите Enter для продолжения...")


# Демонстрация работы всех методов
def demo_mode():
    print("\n" + "="*60)
    print("🎯 ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССА SPACESECTION")
    print("="*60)
    
    # Создаем командный отсек
    command_section = SpaceSection("Командный отсек", 80, 21, "4321")
    
    # Демонстрация работы
    print("\n📊 НАЧАЛЬНОЕ СОСТОЯНИЕ:")
    print(command_section.get_oxygen())
    print(command_section.get_temperature())
    print(command_section.get_pressure())
    
    print("\n🔐 ПРОВЕРКА ДОСТУПА:")
    print(command_section.get_access_code("wrong_password"))
    print(command_section.get_access_code("admin123"))
    
    print("\n⚙️ ИЗМЕНЕНИЕ ПАРАМЕТРОВ:")
    command_section.set_oxygen(95)
    command_section.set_temperature(100)  # Ошибка!
    command_section.set_pressure(5.0)     # Ошибка!
    command_section.set_pressure(1.5)     # Правильно
    
    print("\n🔄 СМЕНА КОДА ДОСТУПА:")
    command_section.set_access_code("4321", "9999")  # Правильно
    command_section.set_access_code("9999", "777")   # Ошибка (не 4 цифры)
    
    print("\n📋 АВАРИЙНЫЙ ОТЧЕТ:")
    command_section.emergency_report("user123")
    command_section.emergency_report("admin123")
    
    print("\n" + "="*60)
    print("🎯 ДЕМОНСТРАЦИЯ РАБОТЫ КЛАССА SPACESHIP")
    print("="*60)
    
    ship = Spaceship()
    ship.check_all_systems()
    ship.auto_check_systems()


# Главная функция
def main():
    print("="*60)
    print("🚀 ЛАБОРАТОРНАЯ РАБОТА: СИСТЕМА БЕЗОПАСНОСТИ КОСМИЧЕСКОГО КОРАБЛЯ")
    print("="*60)
    print("\nВыберите режим работы:")
    print("1. 🎯 Демонстрация работы всех методов")
    print("2. 💬 Интерактивный режим (диалоговая система)")
    print("3. ❌ Выход")
    
    mode = input("\nВаш выбор (1-3): ")
    
    if mode == "1":
        demo_mode()
    elif mode == "2":
        interactive_mode()
    elif mode == "3":
        print("Выход из программы.")
    else:
        print("Неверный выбор!")


# Запуск программы
if __name__ == "__main__":
    main()