# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Отец Кирилла, жениха 1841 года (№ 1).
person("grigorij_efimovich",
       mention("r1:Журавкино/627-298-32/1796/birth/m19/child", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m16/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/8/witness3", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m18/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-1-395/1817/death/m2/relative1", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m2/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m14/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m17/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f40/father", "grigorij_efimovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f1/relative1", "grigorij_efimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/77/member1", "grigorij_efimovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/1/relative1", "grigorij_efimovich_kichaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/87/member11", "grigorij_efimovich"))

# ai: Фамилию пишут и «Кичаев», и «Китаев».
person("petr_iosifovich",
       mention("r1:Журавкино/57-6-63а/1807/birth/m1/child", "petr_iosifovich"),
       mention("r1:Журавкино/12-1-435;part-2/1811/household/2/member5", "petr_iosifovich"),
       mention("r1:Журавкино/12-1-688/1816/household/1а/member3", "petr_iosifovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m52/godfather", "petr_iosifovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m51/father", "petr_iosifovich"),
       mention("r1:Журавкино/12-1-1378/1834/household/1/member3", "petr_iosifovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f6/relative1", "petr_iosifovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f2/father", "petr_iosifovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m20/godfather", "petr_iosifovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f11/father", "petr_iosifovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m26/godfather", "petr_iosifovich_kichaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m7/godfather", "petr_iosifovich_kitaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f18/father", "petr_iosifovich_kitaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m18/godfather", "petr_iosifovich_kitaev"),
       name=Name(surname="Кичаев", aliases=["Китаев"]))

person("vasilij_iosifovich_kichaev",
       mention("r1:Журавкино/57-1-405/1839/birth/m3/godfather", "vasilij_iosifovich_kichaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m4/godfather", "vasilij_iosifovich_kichaev"))
