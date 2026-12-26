# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("anastasija_vasilevna_karpushkina",
       mention("r1:Авдалово/12-1-687;part-2/1816/household/2/member3", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-1-395/1817/marriage/3/bride", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m52/mother", "anastasija_vasilevna"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member4", "anastasija"),
       mention("r1:Журавкино/57-6-168/1836/birth/f14/mother", "anastasija_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m9/mother", "anastasija_vasilevna_karpushkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/m24/mother", "anastasija_vasilevna"))

person("afanasij_jakovlevich_karpushkin",
       mention("r1:Журавкино/1049-10-90/1800/birth/m8/child", "afanasij_jakovlevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/12/member6", "afanasij_jakovlevich"),
       mention("r1:Авдалово/12-1-687;part-2/1816/household/7/member11", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/3/groom", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m22/father", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m27/godfather", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f33/father", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m10/godfather", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m52/father", "afanasij_jakovlevich"),
       mention("r1:Авдалово/12-1-1378;part-2/1834/household/5/member3", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f14/father", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/death/f1/relative1", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/death/f1/relative1", "afanasij_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m9/father", "afanasij_jakovlevich_karpushkin"),
       mention("r1:Журавкино/57-1-409/1842/birth/m24/father", "afanasij_jakovlevich"))
