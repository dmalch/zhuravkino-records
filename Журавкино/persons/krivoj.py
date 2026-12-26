# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("grigorij_feofilaktovich",
       mention("r1:Журавкино/12-1-434;part-1/1811/household/4/member3", "grigorij_feofilaktovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f14/godfather", "grigorij_feofilaktovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f21/godfather", "grigorij_feofilaktovich_krivoj"))

person("avraam_epifanovich",
       mention("r1:Журавкино/12-1-688/1816/household/11/member1", "avraam_epifanovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/2/groom", "avraam_stepanovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/11/witness2", "avraam_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/death/m17/relative1", "avraam_stepanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f14/father", "avraam_epifanovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1е/member1", "avraam_epifanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m26/father", "avraam_epifanovich"),
       mention("r1:Журавкино/57-6-168/1836/death/f17/relative1", "avraam_epifanovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f21/father", "avraam_epifanovich_krivoj"),
       name=Name(patronymic="Степанович", aliases=["Епифанович"]))
