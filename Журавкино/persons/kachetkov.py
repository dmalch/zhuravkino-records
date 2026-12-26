# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Родилась в 1813 году. Четырежды крестила у Дмитрия Петровича Кочеткова: 1835 (женская № 8),
# ai: 1838 (мужская № 15), 1841 (мужская № 8) и 1854 (женская № 18) годы.
person("nadezhda_petrovna_2",
       mention("r1:Журавкино/57-6-80/1813/birth/f9/child", "nadezhda_petrovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/90/member11", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f8/godmother", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m15/godmother", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m8/godmother", "nadezhda_petrovna_kachetkova"))
