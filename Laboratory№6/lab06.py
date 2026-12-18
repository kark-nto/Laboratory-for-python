# 01 Подготовительный эксперимент
class DraftComputer:
    components: list[str] = []

    def __init__(self, name):
        self.name = name


first = DraftComputer("Учебный ПК")
second = DraftComputer("Сервер")
first.components.append("SSD")
print("-----------------------")
print(first.components)
print(second.components)
print(first.components is second.components)
print("-----------------------")


# Исправленный вариант
class DraftComputerFixed:
    def __init__(self, name: str) -> None:
        self.components: list[str] = []

    def add_component(self, component: str) -> None:
        self.components.append(component)


first_fixed = DraftComputerFixed("Учебный ПК")
second_fixed = DraftComputerFixed("Сервер")
first_fixed.components.append("SSD")
print(first_fixed.components)
print(second_fixed.components)
print(first_fixed.components is second_fixed.components)
print("-----------------------")

# Проверка с alies
alies = first_fixed
alies.components.append("RAM")
print(first_fixed.components)
print(second_fixed.components)
print(alies.components)
print(first_fixed.components is second_fixed.components)
print("-----------------------")

# 02 Практикум
PC1 = DraftComputerFixed("Учебный ПК")
PC2 = DraftComputerFixed("Сервер")

PC1.add_component("SSD")
DraftComputerFixed.add_component(PC2, "RAM")

print(PC1.components)
print(PC2.components)
print("-----------------------")

print("ДО", PC1.__dict__)
print("ДО", PC2.__dict__)

PC1.room = "204"  # type: ignore[attr-defined]

print("ПОСЛЕ", PC1.__dict__)
print("ПОСЛЕ", PC2.__dict__)
print("-----------------------")

saved = PC1.components
PC1.add_component("RAM")
print(saved)

saved.append("GPU")
print(PC1.components)
print(PC1.components is saved)
print("-----------------------")


# 03 Исходный класс и контракт до реализации
class Computer:
    """Модель компьютера с проверкой данных и защищённым списком компонентов."""

    def __init__(self, name: str, memory_gb: int) -> None:
        self.name: str = self._validate_text(name, "name")
        self.memory_gb = memory_gb
        self._components: list[str] = []

    @staticmethod
    def _validate_text(value: str, field_name: str) -> str:
        if not isinstance(value, str):
            raise TypeError(f"{field_name} должно быть строкой (str)")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError(f"{field_name} не должно быть пустой строкой")
        return cleaned

    @staticmethod
    def _validate_memory(value: int) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("memory_gb должно быть целым числом (int), но не bool")
        if value <= 0:
            raise ValueError("memory_gb должно быть положительным числом (> 0)")
        return value

    @property
    def memory_gb(self) -> int:
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        self._memory_gb: int = self._validate_memory(value)

    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components)

    def add_component(self, component: str) -> None:
        cleaned = self._validate_text(component, "component")
        self._components.append(cleaned)

    def replace_component(self, old: str, new: str) -> int:
        """Заменить все полные вхождения old на new и вернуть число совпадений."""
        old_clean = self._validate_text(old, "old")
        new_clean = self._validate_text(new, "new")

        count = 0
        if old_clean == new_clean:
            for item in self._components:
                if item == old_clean:
                    count += 1
            return count

        for index, item in enumerate(self._components):
            if item == old_clean:
                self._components[index] = new_clean
                count += 1
        return count

    def __str__(self) -> str:
        return (
            f"{self.name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"
        )

    def __len__(self) -> int:
        return len(self._components)

    def __getitem__(self, index: int) -> str:
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом (int), но не bool")
        return self._components[index]


def test_computer_interface() -> None:
    """Проверка базового интерфейса из примера"""
    pc = Computer("  Учебный ПК  ", 16)
    pc.add_component(" SSD ")
    saved = pc.components
    pc.add_component("GPU")

    assert pc.name == "Учебный ПК"
    assert saved == ("SSD",)
    assert pc.components == ("SSD", "GPU")
    assert len(pc) == 2
    assert pc[0] == "SSD"
    assert pc[-1] == "GPU"
    assert str(pc) == "Учебный ПК: 16 ГБ, компонентов: 2"

    pc.memory_gb = 32
    assert pc.memory_gb == 32


def test_01_creation_and_normalization() -> None:
    """1. Создание и нормализация: имя без крайних пробелов, память, пустой снимок и нулевая длина."""
    pc = Computer("  Учебный ПК  ", 16)

    assert pc.name == "Учебный ПК"
    assert pc.memory_gb == 16
    assert pc.components == ()
    assert len(pc) == 0


def test_02_instance_independence() -> None:
    """2. Независимость экземпляров: добавление в первый компьютер не меняет второй."""
    pc1 = Computer("ПК 1", 16)
    pc2 = Computer("ПК 2", 32)

    pc1.add_component("SSD")

    assert pc1.components == ("SSD",)
    assert pc2.components == ()
    assert len(pc1) == 1
    assert len(pc2) == 0


def test_03_add_and_snapshot() -> None:
    """3. Добавление и снимок: порядок, повторения, нормализация; старый кортеж не меняется."""
    pc = Computer("Рабочая станция", 32)
    pc.add_component("  RAM  ")
    saved = pc.components

    pc.add_component("SSD")
    pc.add_component("RAM")

    assert saved == ("RAM",)
    assert pc.components == ("RAM", "SSD", "RAM")
    assert len(pc) == 3


def test_04_str_and_indexing() -> None:
    """4. Представление и индексы: точный str, длина, первый/последний, IndexError."""
    empty_pc = Computer("Пустой", 8)
    assert str(empty_pc) == "Пустой: 8 ГБ, компонентов: 0"
    assert len(empty_pc) == 0

    try:
        _ = empty_pc[0]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError для пустого объекта")

    pc = Computer("Учебный ПК", 16)
    pc.add_component("SSD")
    pc.add_component("GPU")

    assert str(pc) == "Учебный ПК: 16 ГБ, компонентов: 2"
    assert len(pc) == 2
    assert pc[0] == "SSD"
    assert pc[-1] == "GPU"

    try:
        _ = pc[2]
    except IndexError:
        pass
    else:
        raise AssertionError("Ожидалось исключение IndexError за границей списка")


def test_05_valid_memory_update() -> None:
    """5. Корректное изменение памяти: setter принимает положительное целое значение."""
    pc = Computer("Сервер", 16)
    pc.memory_gb = 64
    assert pc.memory_gb == 64


def test_06_invalid_memory() -> None:
    """6. Ошибочная память: 0 и <0 -> ValueError, str и True -> TypeError; состояние сохраняется."""
    pc = Computer("Сервер", 32)

    for bad_value in (0, -8):
        try:
            pc.memory_gb = bad_value
        except ValueError:
            pass
        else:
            raise AssertionError(f"Ожидалось ValueError для memory_gb={bad_value}")
        assert pc.memory_gb == 32

    for bad_type in ("16", True):
        try:
            pc.memory_gb = bad_type  # type: ignore[assignment]
        except TypeError:
            pass
        else:
            raise AssertionError(f"Ожидалось TypeError для memory_gb={bad_type!r}")
        assert pc.memory_gb == 32

    try:
        Computer("Плохой", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError в конструкторе для 0")

    try:
        Computer("Плохой", True)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError в конструкторе для True")


def test_07_invalid_strings() -> None:
    """7. Ошибочные строки: пустое/пробельное имя, пустой компонент и неверный тип."""
    for bad_name in ("", "   "):
        try:
            Computer(bad_name, 16)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Ожидалось ValueError для name={bad_name!r}")

    pc = Computer("Тест", 16)
    pc.add_component("SSD")

    try:
        pc.add_component("   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError для пробельного компонента")
    assert pc.components == ("SSD",)

    try:
        pc.add_component(123)  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для нестрокового компонента")
    assert pc.components == ("SSD",)


def test_08_components_read_only() -> None:
    """8. Свойство только для чтения: присваивание components вызывает AttributeError."""
    pc = Computer("Офисный ПК", 16)
    pc.add_component("SSD")

    try:
        pc.components = ()  # type: ignore[misc]
    except AttributeError:
        pass
    else:
        raise AssertionError(
            "Ожидалось исключение AttributeError при записи в components"
        )

    assert pc.components == ("SSD",)


def test_09_variant_main_case() -> None:
    """9. Основной случай варианта 1: замена всех полных вхождений с сохранением порядка."""
    pc = Computer("Учебный ПК", 16)
    pc.add_component("HDD")
    pc.add_component("GPU")
    pc.add_component("HDD")

    replaced = pc.replace_component("HDD", "SSD")

    assert replaced == 2
    assert pc.components == ("SSD", "GPU", "SSD")
    assert len(pc) == 3


def test_10_variant_edge_cases() -> None:
    """10. Особые случаи варианта 1: пустой ПК, нет совпадений, нормализация, old==new, ошибки."""
    empty_pc = Computer("Пустой", 8)
    assert empty_pc.replace_component("HDD", "SSD") == 0
    assert empty_pc.components == ()

    pc = Computer("Лаб ПК", 32)
    pc.add_component("HDD")
    pc.add_component("HDD 1 TB")
    pc.add_component("RAM")

    # Отсутствие совпадений
    assert pc.replace_component("GPU", "RTX") == 0
    assert pc.components == ("HDD", "HDD 1 TB", "RAM")

    # Нормализация и отсутствие частичной замены
    assert pc.replace_component("  HDD  ", "  SSD  ") == 1
    assert pc.components == ("SSD", "HDD 1 TB", "RAM")

    # old == new (после strip)
    assert pc.replace_component("RAM", "  RAM  ") == 1
    assert pc.components == ("SSD", "HDD 1 TB", "RAM")

    # Ошибочный тип аргумента
    try:
        pc.replace_component(123, "SSD")  # type: ignore[arg-type]
    except TypeError:
        pass
    else:
        raise AssertionError("Ожидалось TypeError для нестрокового old")
    assert pc.components == ("SSD", "HDD 1 TB", "RAM")

    # Ошибочный new при корректном old
    try:
        pc.replace_component("SSD", "   ")
    except ValueError:
        pass
    else:
        raise AssertionError("Ожидалось ValueError для пробельного new")
    assert pc.components == ("SSD", "HDD 1 TB", "RAM")


import platform
import sys


class RegularPoint:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class SlottedPoint:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


def run_slots_experiment():
    print("\n=== Эксперимент: RegularPoint и SlottedPoint ===")
    print(f"Python: {platform.python_version()} ({platform.python_implementation()})")

    reg = RegularPoint(1, 2)
    slt = SlottedPoint(1, 2)

    # 1. Изменение существующего атрибута x
    reg.x = 10
    slt.x = 10
    print(f"1. Изменение x: reg.x={reg.x}, slt.x={slt.x}")

    # 2. Присваивание нового атрибута xx
    reg.xx = 99
    print(f"2. reg.xx = {reg.xx}")
    try:
        slt.xx = 99
    except AttributeError as exc:
        print(f"2. slt.xx вызвал {type(exc).__name__}: {exc}")

    # 3. Наличие __dict__
    print(f"3. hasattr(reg, '__dict__') = {hasattr(reg, '__dict__')}")
    print(f"3. hasattr(slt, '__dict__') = {hasattr(slt, '__dict__')}")

    # 4. Запись строки в x (без проверки типов)
    reg.x = "текст"
    slt.x = "текст"
    print(f"4. Строка в x: reg.x={reg.x!r}, slt.x={slt.x!r}")

    # 5. Размеры через sys.getsizeof()
    reg_size = sys.getsizeof(reg)
    reg_dict_size = sys.getsizeof(reg.__dict__)
    slt_size = sys.getsizeof(slt)
    print(f"5. sys.getsizeof(reg) = {reg_size} байт")
    print(f"5. sys.getsizeof(reg.__dict__) = {reg_dict_size} байт")
    print(f"5. sys.getsizeof(slt) = {slt_size} байт")


if __name__ == "__main__":
    test_01_creation_and_normalization()
    test_02_instance_independence()
    test_03_add_and_snapshot()
    test_04_str_and_indexing()
    test_05_valid_memory_update()
    test_06_invalid_memory()
    test_07_invalid_strings()
    test_08_components_read_only()
    test_09_variant_main_case()
    test_10_variant_edge_cases()
    print("Все 10 тестов успешно пройдены!")
    run_slots_experiment()
