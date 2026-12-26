# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Жена пономаря Фёдора Никитича, венчаны 15.05.1839 (№ 8). Первые дети: Гавриил (1840, мужская №
# ai: 10), Пелагея (1841, женская № 31), Екатерина (1842, женская № 33).
person("nadezhda_petrovna_molchanova",
       mention("r1:Журавкино/57-1-405/1839/marriage/8/bride", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m10/mother", "nadezhda_petrovna_molchanova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f31/mother", "nadezhda_petrovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/f33/mother", "nadezhda_petrovna"))

# ai: Пономарь; жена Надежда Петровна, венчаны 15.05.1839 (№ 8). Первые дети: Гавриил (1840, мужская
# ai: № 10), Пелагея (1841, женская № 31), Екатерина (1842, женская № 33).
person("fedor_nikitich_molchanov",
       mention("r1:Журавкино/57-1-405/1839/marriage/8/groom", "fedor_nikitich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m10/father", "fedor_nikitich_molchanov"),
       mention("r1:Журавкино/57-1-406/1840/death/m16/relative1", "fedor_nikitich_molchanov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f31/father", "fedor_nikitich"),
       mention("r1:Журавкино/57-1-409/1842/birth/f33/father", "fedor_nikitich"))

person("gavriil_fedorovich_molchanov",
       mention("r1:Журавкино/57-1-406/1840/birth/m10/child", "gavriil_fedorovich_molchanov"),
       mention("r1:Журавкино/57-1-406/1840/death/m16/deceased", "gavriil_fedorovich_molchanov"))
