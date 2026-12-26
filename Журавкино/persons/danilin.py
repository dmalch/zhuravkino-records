# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

# ai: Венчан 5.11.1841 (№ 15), 25 лет, с Ириной Фёдоровной Ермилкиной; сын Флор родился 12.08.1842
# ai: (мужская № 21).
person("iosif_ivanovich_danilin",
       mention("r1:Журавкино/57-6-225/1841/marriage/15/groom", "iosif_ivanovich"),
       mention("r1:Журавкино/57-1-409/1842/birth/m21/father", "iosif_ivanovich_danilin"))
