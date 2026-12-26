# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Residence, mention, person

person("grigorij_denisovich",
       mention("r1:Журавкино/12-1-688/1816/household/1в/member6", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/7/groom", "grigorij_denisovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/1/witness1", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f21/godfather", "grigorij_denisovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m42/relative1", "grigorij_denisovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m51/godfather", "grigorij_denisovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/15/member2", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f5/godfather", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m33/godfather", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f13/godfather", "grigorij_denisovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f39/father", "grigorij_denisovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/6/relative1", "grigorij_denisovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f19/godfather", "grigorij_denisovich_novichek"),
       mention("r1:Журавкино/57-1-409/1842/birth/m5/godfather", "grigorij_denisovich"),
       fixed=[Residence("Авдалово")])
