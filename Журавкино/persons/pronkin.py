# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("natalja_larionovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f19/godmother", "natalja_ilarionovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/6/member3", "natalja"),
       mention("r1:Журавкино/57-6-168/1836/birth/m36/mother", "natalja_ilarionovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m5/godmother", "natalja_ilarionovna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f20/mother", "natalja_ilarionovna_pronkina"))

person("vasilij_jakovlevich_pronkin",
       mention("r1:Журавкино/57-1-394/1815/birth/m10/child", "vasilij_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/3/member10", "vasilij_jakovlevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/6/member2", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m36/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/3/witness2", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/9/witness2", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m7/relative1", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/marriage/1/witness1", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f20/father", "vasilij_jakovlevich_pronkin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/6/witness1", "vasilij_jakovlevich_pronkin"))

person("irina_fedorovna_pronkina",
       mention("r1:Журавкино/57-1-405/1839/birth/m8/godmother", "irina_fedorovna_pronkina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m1/godmother", "irina_fedorovna_pronkina"))
