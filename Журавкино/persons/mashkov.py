# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Авксентия Макаровича. Фамилию семьи пишут по-разному: «Мазурин», «Мотурин» (1841, мужская
# ai: № 10), «Машков» (1838).
person("marfa_vasilevna",
       mention("r1:Журавкино/57-6-105/1822/marriage/10/bride", "marfa_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/58/member3", "marfa"),
       mention("r1:Журавкино/57-6-168/1836/birth/f1/mother", "marfa_vasilevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f10/mother", "marfa_vasilevna_mashkova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m10/mother", "marfa_vasilevna_moturina"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member6", "marfa_vasilevna"),
       name=Name(surname="Машкова", aliases=["Мотурина"]))

# ai: Фамилию семьи пишут по-разному: «Мазурин», «Мотурин» (1841, мужская № 10), «Машков» (1838).
person("avksentij_makarovich_mazurin",
       mention("r1:Журавкино/57-6-45/1803/birth/m4/child", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m24/godfather", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/10/groom", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m30/father", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f13/father", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m30/father", "avksentij_makarovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/58/member2", "avksentij_makarovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m5/relative1", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f1/father", "avksentij_makarovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f12/relative1", "avksentij_makarovich_mazurin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f10/father", "avksentij_makarovich_mashkov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/8/witness2", "avksentij_makarovich_mazurin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m10/father", "avksentij_makarovich_moturin"),
       mention("r1:Журавкино/12-1-1767/1850/household/66/member2", "avksentij_makarovich"),
       name=Name(surname="Машков", aliases=["Мазурин", "Мотурин"]))
