# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("petr_ivanovich_injutkin",
       mention("r1:Журавкино/57-1-405/1839/marriage/1/groom", "petr_ivanovich_injutkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f33/father", "petr_ivanovich"),
       mention("r1:Журавкино/57-1-409/1842/death/f6/relative1", "petr_ivanovich_injutkin"))

# ai: Дочь Петра Ивановича Инюткина: родилась 27.09.1841 (женская № 33), умерла 28.03.1842 (женская
# ai: № 6), «полгода».
person("pelageja_petrovna_injutkina",
       mention("r1:Журавкино/57-6-225/1841/birth/f33/child", "pelageja_petrovna"),
       mention("r1:Журавкино/57-1-409/1842/death/f6/deceased", "pelageja_petrovna"))
