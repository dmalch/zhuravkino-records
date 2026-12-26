# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Трижды крестила у Сергея Ивановича Нокина и Юлианы Герасимовны: 1836, 1839 и 1841 годы.
# ai: Наталья Ивановна Траканова, мать в 1839 году (женская № 40), — другая.
person("natalja_ivanovna_pjalkina",
       mention("r1:Журавкино/57-6-168/1836/birth/f15/godmother", "natalja_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f23/godmother", "natalja_ivanovna_pjalkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m23/godmother", "natalja_ivanovna_pjalkina"))
