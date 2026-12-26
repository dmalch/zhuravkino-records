# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("fedor_jakovlevich_antropkin",
       mention("r1:Журавкино/57-6-148/1832/marriage/16/groom", "fedor_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/54/member9", "fedor_iosifovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m5/father", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/death/m9/relative1", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/6/groom", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f10/father", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/death/f17/relative1", "fedor_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f2/father", "fedor_jakovlevich_antropkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f2/father", "fedor_jakovlevich_antropkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member9", "fedor_jakovlevich"),
       name=Name(aliases=["Иосифович"]))

person("praskovja_egorovna_antropkina",
       mention("r1:Журавкино/57-1-404/1835/marriage/6/bride", "praskovja_egorovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f10/mother", "praskovja_egorovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f2/mother", "praskovja_egorovna_antropkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f2/mother", "praskovja_egorovna_antropkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member11", "praskovja_egorovna"))

person("ksenija_fedorovna_antropkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f2/child", "ksenija_fedorovna_antropkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/61/member12", "ksenija_fedorovna"))
