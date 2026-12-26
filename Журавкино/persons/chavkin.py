# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("fedor_kirillovich_chavkin",
       mention("r1:Журавкино/57-6-68/1809/birth/m10/child", "fedor_kirillovich"),
       mention("r1:Журавкино/57-6-118/1826/marriage/5/groom", "fedor_kirillovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f10/father", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-6-153/1833/death/f13/relative1", "fedor_kirillovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m29/godfather", "fedor_kirillovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/3/member3", "fedor_kirillovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f10/godfather", "fedor_kirillovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m35/godfather", "fedor_kirillovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m8/father", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-6-172/1837/death/m27/relative1", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m6/godfather", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f38/father", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/4/witness3", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/6/witness2", "fedor_kirillovich_chavkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/3/member2", "fedor_kirillovich"),
       name=Name(aliases=["Киреевич"]))

person("makrina_fedorovna_chavkina",
       mention("r1:Журавкино/57-6-153/1833/birth/f10/child", "makrina_fedorovna_chavkina"),
       mention("r1:Журавкино/57-6-153/1833/death/f13/deceased", "makrina_fedorovna"))

person("stepanida_gavriilovna_chavkina",
       mention("r1:Журавкино/57-6-118/1826/marriage/5/bride", "stepanida_gavriilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f10/mother", "stepanida_gavriilovna_chavkina"),
       mention("r1:Журавкино/12-1-1385/1834/household/3/member4", "stepanida"),
       mention("r1:Журавкино/57-6-172/1837/birth/m8/mother", "stepanida_gavriilovna_chavkina"),
       mention("r1:Журавкино/57-6-181/1838/birth/f38/mother", "stepanida_gavriilovna_chavkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/3/member3", "stepanida_gavriilovna"),
       name=Name(aliases=["Стефанида"]))

person("dmitrij_fedorovich_chavkin",
       mention("r1:Журавкино/57-6-172/1837/birth/m8/child", "dmitrij_fedorovich_chavkin"),
       mention("r1:Журавкино/57-6-172/1837/death/m27/deceased", "dmitrij_fedorovich_chavkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/3/member4", "dmitrij_fedorovich"))

person("kuzma_georgievich_chavkin",
       mention("r1:Журавкино/57-7-81/1907/marriage/17/groom", "kuzma_georgievich_chavkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/1024/person", "kuzma_egorovich_chavkin"),
       name=Name(aliases=["Егорович"]))
