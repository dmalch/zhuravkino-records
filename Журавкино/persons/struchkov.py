# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("makar_iakimovich",
       mention("r1:Журавкино/57-1-391/1810/birth/m14/child", "makar_iakimovich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/11/member5", "makar_iakimovich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/8/member5", "makar_iakimovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/17/groom", "makar_iakimovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m32/father", "makar_iakimovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member11", "makar_iakimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m6/father", "makar_trofimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m32/father", "makar_iakimovich"),
       mention("r1:Журавкино/57-1-405/1839/death/m18/relative1", "makar_iakimovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/f29/father", "makar_iakimovich_struchkov"),
       name=Name(aliases=["Трофимович"]))

person("afanasija_petrovna",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/10/member5", "afanasija_petrovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/17/bride", "afanasija_petrovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f33/godmother", "afanasija_petrovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/14/member12", "afanasija"),
       mention("r1:Журавкино/57-1-404/1835/birth/m6/mother", "afanasija_petrovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m32/mother", "afanasija_petrovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/f29/mother", "afanasija_petrovna_struchkova"))
