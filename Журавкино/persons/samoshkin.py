# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Жена Феофана Ивановича Самошкина.
person("anna_faddeevna",
       mention("r1:Журавкино/57-1-400/1828/marriage/5/bride", "anna_faddeevna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/9/witness4", "anna_faddeevna"),
       mention("r1:Журавкино/57-6-134/1830/marriage/3/witness4", "anna_faddeevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f2/mother", "anna_faddeevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/67/member5", "anna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f21/mother", "anna_faddeevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f45/mother", "anna_faddeevna_samoshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/m3/mother", "anna_faddeevna_sjamoshkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/77/member5", "anna_faddeevna"),
       name=Name(surname="Самошкина", aliases=["Сямошкина"]))

# ai: Жена Анна Фаддеевна. Фамилию пишут по-разному: «Самошкин», «Сямошкин», «Сямошин», а в 1839
# ai: году (мужская № 5) «Симонов». Пять раз крестил у Савелия (Саввы) Онисимовича Бармина: 1827,
# ai: 1830, 1835, 1839 и 1844 годы.
person("feofan_ivanovich_samoshkin",
       mention("r1:Журавкино/57-6-80/1813/birth/m11/child", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m39/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/5/groom", "feofan_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m32/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m26/father", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f33/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f2/father", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f7/relative1", "feofan_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/67/member4", "feofan_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m17/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/death/f22/relative1", "feofan_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f25/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f21/father", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f22/godfather", "feofan_ivanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f45/father", "feofan_ivanovich_samoshkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m5/godfather", "feofan_ivanovich_simonov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m2/godfather", "feofan_ivanovich_sjamoshkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m3/father", "feofan_ivanovich_sjamoshkin"),
       mention("r1:Журавкино/57-6-225/1841/death/f12/relative1", "feofan_ivanovich_sjamoshin"),
       mention("r1:Журавкино/57-1-409/1842/death/m5/relative1", "feofan_ivanovich_sjamoshkin"),
       mention("r1:Журавкино/57-6-245/1843/birth/m17/godfather", "feofan_ivanovich_sjamoshkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/77/member2", "feofan_ivanovich"),
       name=Name(surname="Самошкин", aliases=["Симонов", "Сямошкин", "Сямошин"]))

# ai: Дочь Феофана Ивановича: родилась 18.11.1838, умерла 16.08.1841, «3 года». Фамилия в записи о
# ai: смерти «Сямошина».
person("ekaterina_feofanovna_samoshkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f45/child", "ekaterina_feofanovna_samoshkina"),
       mention("r1:Журавкино/57-6-225/1841/death/f12/deceased", "ekaterina_feofanovna"),
       name=Name(aliases=["Сямошина"]))
