# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Date, Known, Name, Residence, mention, person

# ai: Урождённая Цыбина, родилась в 1818 году (женская № 11), венчана 2.04.1839 (№ 5) с Антоном
# ai: Михайловичем Сяминым. В ревизии 1850 года (двор 92) она «Авдотья Иванова», 38 лет;
# ai: по рождению ей 32.
person("evdokija_ivanovna_sjamina",
       mention("r1:Журавкино/57-6-96/1818/birth/f11/child", "evdokija_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/42/member5", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/bride", "evdokija_ivanovna_tsybina"),
       mention("r1:Журавкино/57-1-406/1840/birth/m17/mother", "evdokija_ivanovna_sjamina"),
       mention("r1:Журавкино/57-1-416/1846/birth/f42/mother", "evdokija_ivanovna_sjamina"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member15", "evdokija_ivanovna"),
       mention("r1:Журавкино/57-6-367/1853/birth/f39/mother", "evdokija_ivanovna_sjamina"))

# ai: Сямин; фамилия стоит в записи 1839 года (женская № 14).
person("mihail_semenovich",
       mention("r1:Журавкино/57-6-40а/1802/birth/m13/child", "mihail_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/1/groom", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m2/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m17/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/m16/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f17/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f6/father", "mihail_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member4", "mihail_semenovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m1/father", "mihail_semenovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/relative1", "mihail_semenovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f14/godfather", "mihail_semenovich_sjamin"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member1", "mihail_semenovich"))

person("petr_mihajlovich_sjamin",
       mention("r1:Журавкино/57-6-90/1816/birth/m2/child", "petr_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member8", "petr_mihajlovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f18/father", "petr_mihajlovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f12/father", "petr_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m29/father", "petr_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f6/father", "petr_mihajlovich_semin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/13/witness3", "petr_mihajlovich_semin"),
       mention("r1:Журавкино/57-1-409/1842/death/f13/relative1", "petr_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/19/witness4", "petr_mihajlovich_semin"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member2", "petr_mihajlovich"),
       name=Name(surname="Сямин", aliases=["Семин"]))

person("sofja_florovna_sjamina",
       mention("r1:Журавкино/57-6-45/1803/birth/f5/child", "sofja_florovna"),
       mention("r1:Журавкино/57-1-397/1823/birth/f17/godmother", "sofja_florovna"),
       mention("r1:Журавкино/57-1-400/1828/birth/f16/godmother", "sofja_florovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f7/godmother", "sofja_florovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m26/godmother", "sofja_florovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/72/member3", "sofja_florovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f18/mother", "sofja_florovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f12/mother", "sofja_florovna_sjamina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m29/mother", "sofja_florovna_sjamina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f6/mother", "sofja_florovna_semina"),
       mention("r1:Журавкино/57-1-409/1842/death/f15/deceased", "sofja_florovna_sjamina"),
       name=Name(surname="Сямина", aliases=["Семина"]))

person("justina_petrovna_sjamina",
       mention("r1:Журавкино/57-6-172/1837/birth/f12/child", "justina_petrovna_sjamina"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member14", "justina_petrovna"),
       known=[Known(Name(surname="Силкина", maiden="Сямина"))],
       fixed=[Residence("Каргашино")])

person("anton_mihajlovich",
       mention("r1:Журавкино/57-6-96/1818/birth/m17/child", "anton_mihajlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member9", "anton_mihajlovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/groom", "anton_mihajlovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/m17/father", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/5/witness4", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/10/witness4", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-6-225/1841/death/m8/relative1", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f30/godfather", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-1-416/1846/birth/f42/father", "anton_mihajlovich_sjamin"),
       mention("r1:Журавкино/12-1-1767/1850/household/92/member4", "anton_mihajlovich"),
       mention("r1:Журавкино/57-6-367/1853/birth/f39/father", "anton_mihajlovich_sjamin"))

# ai: Урождённая Сямина, дочь Михаила Семёновича, родилась 27.04.1827 (женская № 17). Венчана
# ai: 20.01.1846 (№ 3) с Яковом Михайловичем Сандиным; крёстные у их детей с 1848 по 1866 год —
# ai: Михайловичи Сямины, по отчеству её братья.
person("pelageja_mihajlovna",
       mention("r1:Журавкино/57-6-124/1827/birth/f17/child", "pelageja_mihajlovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/82/member6", "pelageja_mihajlovna"),
       mention("r1:Журавкино/57-1-416/1846/birth/f42/godmother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/?-?-?/1848/birth/m3/mother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/57-1-425а/1850/birth/f30/mother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/12-1-1767/1850/household/99/member17", "pelageja_mihajlovna"),
       mention("r1:Журавкино/57-6-367/1853/birth/m11/mother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/57-6-367/1853/birth/f39/godmother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/57-1-431/1855/birth/f19/mother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/57-6-407/1857/birth/m_1/mother", "pelageja_mihajlovna_sandina"),
       mention("r1:Журавкино/57-6-498/1866/birth/m32/mother", "pelageja_mihajlovna_sandina"),
       name=Name(maiden="Сямина"),
       fixed=[Birth(Date(1827, 5, 9), place="Журавкино"), Baptism(Date(1827, 5, 12), place="Журавкино")])

# ai: Сын Антона Михайловича и Евдокии Ивановны: родился 12.08.1840, умер 8.08.1841.
person("miron_antonovich_sjamin",
       mention("r1:Журавкино/57-1-406/1840/birth/m17/child", "miron_antonovich_sjamin"),
       mention("r1:Журавкино/57-6-225/1841/death/m8/deceased", "miron_antonovich_sjamin"))

# ai: Дочь Петра Михайловича: родилась 5.02.1842 (женская № 6), умерла 13.06.1842 (женская № 13), «4
# ai: месяца». Фамилию пишут «Семина» и «Сямина».
person("agafja_petrovna_semina",
       mention("r1:Журавкино/57-1-409/1842/birth/f6/child", "agafja_petrovna_semina"),
       mention("r1:Журавкино/57-1-409/1842/death/f13/deceased", "agafja_petrovna"),
       name=Name(maiden="Сямина", aliases=["Семина"]))

# ai: Крестил у Якова Михайловича и Пелагеи Михайловны Сандиных в 1848, 1855 и 1857 годах; по
# ai: отчеству — брат Пелагеи, урождённой Сяминой. В 1855-м он назван «Сандиным».
person("mark_mihajlovich_sjamin",
       mention("r1:Журавкино/?-?-?/1848/birth/m3/godfather", "mark_mihajlovich_sjamin"),
       mention("r1:Журавкино/57-1-431/1855/birth/f19/godfather", "mark_mihajlovich_sandin"),
       mention("r1:Журавкино/57-6-407/1857/birth/m_1/godfather", "mark_mihajlovich_sjamin"),
       name=Name(aliases=["Сандин"]))

person("pelageja_mihajlovna_sjamina",
       mention("r1:Журавкино/57-1-406/1840/birth/m17/godmother", "pelageja_mihajlovna_sjamina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f6/godmother", "pelageja_mihajlovna_sjamina"))
