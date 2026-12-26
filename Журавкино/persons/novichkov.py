# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Крестила четверых детей Прохора Фёдоровича Роткина (в 1840 году он записан «Прокопием») и
# ai: Екатерины Ефимовны: 1835 (женская № 5), 1837 (мужская № 22), 1840 (женская № 6) и 1841
# ai: (женская № 22) годы, трижды вместе с Терентием Фёдоровичем Лескиным. Её помещика и фамилию
# ai: писец называл по-разному: Кугушев или Енгалычев, «Филина» или «Новичкова».
person("anna_maksimovna",
       mention("r1:Журавкино/57-6-148/1832/marriage/8/bride", "anna_maksimovna"),
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member8", "anna"),
       mention("r1:Журавкино/57-1-404/1835/birth/f5/godmother", "anna_maksimovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f27/mother", "anna_maksimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m22/godmother", "anna_maksimovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/f4/godmother", "anna_maksimovna_filina"),
       mention("r1:Журавкино/57-1-406/1840/birth/f6/godmother", "anna_maksimovna_novichkova"),
       mention("r1:Журавкино/57-1-406/1840/birth/m14/mother", "anna_maksimovna_novikova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f22/godmother", "anna_maksimovna_filina"),
       name=Name(surname="Новичкова", aliases=["Филина", "Новикова"]))

# ai: Родился около 1796–1799 года: 35 лет в ревизии 1834-го, 42 в записи о смерти 1838-го. Ревизия
# ai: 1850 года, повторяя его возраст на 1834-й, ставит «50»: описка при переписывании.
person("ksenofont_filippovich_novichkov",
       mention("r1:Журавкино/12-1-1385/1834/household/1/member2", "ksenofont_filippovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m2/deceased", "ksenofont_filippovich_novichkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/1/member1", "ksenofont_filippovich"))

# ai: Фамилию пишут по-разному: «Навичков» (1837, № 4), «Навиков» (1841, женская № 1), «Новиков»
# ai: (1843, женская № 28).
person("isidor_sergeevich_novichkov",
       mention("r1:Авдалово/12-1-1384;part-2/1834/household/5/member9", "isidor_sergeevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/4/groom", "isidor_sergeevich_novichkov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f14/godfather", "isidor_sergeevich"),
       mention("r1:Журавкино/57-6-225/1841/birth/f1/godfather", "isidor_sergeevich_navikov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m1/godfather", "isidor_sergeevich"),
       name=Name(surname="Новичков", aliases=["Навиков"]))
