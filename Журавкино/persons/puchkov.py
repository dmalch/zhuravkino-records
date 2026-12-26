# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Residence, mention, person

person("vassa_petrovna_puchkova",
       mention("r1:Журавкино/57-6-168/1836/birth/m22/godmother", "vassa_petrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m19/godmother", "vassa_petrovna_puchkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f3/godmother", "vassa_petrovna_puchkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m7/godmother", "vassa_petrovna_puchkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f15/godmother", "vassa_petrovna_puchkova"),
       name=Name(surname="Пучкова", aliases=["Пучькова"]),
       fixed=[Residence("Авдалово")])
