# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Из Каргашина, дочь Ивана Петровича Елнина; 6.04.1841 (№ 9), 18 лет, вышла за Герасима
# ai: Ивановича Чижаева. Восприемницы Анастасия Ивановна Цыбина и Анастасия Ивановна Чапаева —
# ai: другие женщины.
person("anastasija_ivanovna_elnina",
       mention("r1:Журавкино/57-6-225/1841/marriage/9/bride", "anastasija_ivanovna_elnina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f11/mother", "anastasija_ivanovna_chizhaeva"))
