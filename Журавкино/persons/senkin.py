# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("agafja_egorovna_senkina",
       mention("r1:Журавкино/57-6-105/1822/marriage/9/bride", "agafja_egorovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m34/mother", "agafja_egorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member3", "agafja"),
       mention("r1:Журавкино/57-6-172/1837/birth/m2/mother", "agafja_egorovna_senkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f41/mother", "agafja_egorovna_senkina"),
       name=Name(surname="Сенкина", aliases=["Сенькина"]))

# ai: Первая жена, Агафья Егоровна, умерла 22.08.1848 (женская № 19); в ревизии 1850 года (двор 35)
# ai: записана вторая, Ефросинья Филипповна. Крёстный у четверых его детей, в 1830, 1833, 1837 и
# ai: 1839 годах, — Перфил Иванович Бармин; в 1830-м (женская № 27) он назван «Порфирием».
person("semen_ivanovich_senkin",
       mention("r1:Журавкино/57-6-105/1822/marriage/9/groom", "semen_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f19/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m9/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f27/father", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m34/father", "semen_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/32/member2", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m2/father", "semen_ivanovich_senkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f41/father", "semen_ivanovich_senkin"),
       mention("r1:Журавкино/57-1-406/1840/death/f5/relative1", "semen_ivanovich_senkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/35/member2", "semen_ivanovich"),
       name=Name(surname="Сенкин", aliases=["Сенькин"]))

# ai: Жених 1839 года (№ 4) и отец в 1841-м (мужская № 26), жена Агафья Моисеевна.
person("maksim_ivanovich_senkin",
       mention("r1:Журавкино/57-1-405/1839/marriage/4/groom", "maksim_ivanovich_senkin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/10/witness3", "maksim_ivanovich_senkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m26/father", "maksim_ivanovich_senkin"))

person("semen_ivanovich_3",
       mention("r1:Журавкино/57-6-153/1833/birth/m23/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m18/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m21/godfather", "semen_ivanovich"),
       mention("r1:Журавкино/57-6-225/1841/birth/f13/godfather", "semen_ivanovich_senkin"))

person("nikita_gordeevich_senkin",
       mention("r1:Журавкино/57-8-87/1909/birth/f22/godfather", "nikita_gordeevich_senkin"),
       mention("r1:Журавкино/57-8-87/1911/birth/m32/godfather", "nikita_gordeevich_senkin"))

person("praskovja_semenovna_3",
       mention("r1:Журавкино/57-1-405/1839/birth/f41/child", "praskovja_semenovna_senkina"),
       mention("r1:Журавкино/57-1-406/1840/death/f5/deceased", "praskovja_semenovna"))
