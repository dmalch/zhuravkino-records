# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("varvara_ivanovna_3",
       mention("r1:Журавкино/57-6-148/1832/marriage/10/bride", "varvara_ivanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m28/mother", "varvara_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/85/member8", "varvara"),
       mention("r1:Журавкино/57-6-225/1841/birth/f25/mother", "varvara_ivanovna_leksutkina"))

# ai: Жена Прасковья названа «Сергиевой» в 1840 году (женская № 19) и «Егоровой» в 1841-м (женская №
# ai: 3). Дочь Вера родилась 10.09.1840, умерла 29.04.1841, «полгода».
person("platon_petrovich_leksutkin",
       mention("r1:Журавкино/57-1-406/1840/birth/f19/father", "platon_petrovich_leksutkin"),
       mention("r1:Журавкино/57-6-225/1841/death/f3/relative1", "platon_petrovich_leksutkin"),
       mention("r1:Журавкино/57-6-225/1841/death/f4/relative1", "platon_petrovich_leksutkin"))

person("praskovja_sergeevna_leksutkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f19/mother", "praskovja_sergeevna_leksutkina"),
       mention("r1:Журавкино/57-6-225/1841/death/f3/deceased", "praskovja_egorovna_leksutkina"),
       name=Name(aliases=["Егоровна"]))

person("vera_platonovna_leksutkina",
       mention("r1:Журавкино/57-1-406/1840/birth/f19/child", "vera_platonovna_leksutkina"),
       mention("r1:Журавкино/57-6-225/1841/death/f4/deceased", "vera_platonovna"))
