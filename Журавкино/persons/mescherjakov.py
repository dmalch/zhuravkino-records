# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Сын Эммануила Григорьевича: в ревизии 1834 года (двор 9) ему 15 лет, при венчании в январе 1839-го 20. В ревизии
# ai: 1850 года (д. 1764, семья 14; здесь её пока нет) он «Федотъ, 15 → 31», жена Варвара Федорова.
person("fedot_manuilovich_mescherjakov",
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member5", "fedot_emmanuilovich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/2/groom", "fedot_manuilovich_mescherjakov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f20/father", "fedot_manuilovich_mescherjakov"),
       mention("r1:Журавкино/57-6-225/1841/death/f5/relative1", "fedot_manuilovich_mescharekov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f26/father", "fedot_manuilovich"),
       name=Name(given="Федот", patronymic="Мануилович", surname="Мещеряков",
                 aliases=["Эммануилович", "Мещареков"]))

# ai: Дочь Федота Мануиловича: родилась 27.09.1840 (женская № 20), умерла 30.05.1841 (женская № 5), «полгода».
# ai: Имя приведено к современному виду, в записях она «Устинья».
person("justina_fedotovna_mescherjakova",
       mention("r1:Журавкино/57-1-406/1840/birth/f20/child", "justina_fedotovna_mescherjakova"),
       mention("r1:Журавкино/57-6-225/1841/death/f5/deceased", "justina_fedotovna"),
       name=Name(given="Юстина", surname="Мещерякова", aliases=["Мещарекова"]))

# ai: Брат Федота Мануиловича: в ревизии 1834 года (двор 9) ему 12 лет, при венчании в январе 1842-го 18. В ревизии
# ai: 1850 года (д. 1764, семья 14; здесь её пока нет) он «12 → 28», жена Авдотья Петрова, она же Евдокия венчания.
person("pavel_manuilovich_mescherjakov",
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member6", "pavel_emmanuilovich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/2/witness2", "pavel_manuilovich_mescharekov"),
       mention("r1:Журавкино/57-1-409/1842/marriage/3/groom", "pavel_manuilovich_mescharekov"),
       name=Name(patronymic="Мануилович", surname="Мещеряков", aliases=["Эммануилович", "Мещареков"]))

person("mihail_vasilevich_mescherjakov",
       mention("r1:Журавкино/1049-10-90/1800/birth/m9/child", "mihail_vasilevich"),
       mention("r1:Авдалово/12-1-436;Авдалово/1811/household/6/member4", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/5/groom", "mihail_vasilevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member4", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/f1/father", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/death/f11/relative1", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/17/witness2", "mihail_vasilevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m16/father", "mihail_vasilevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f17/godfather", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f9/father", "mihail_vasilevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member8", "mihail_vasilevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m8/father", "mihail_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-6-181/1838/death/m4/relative1", "mihail_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-6-181/1838/death/m10/relative1", "mihail_vasilevich_mescherjakov"))

person("agafja_kondratevna_mescherjakova",
       mention("r1:Журавкино/57-6-118/1826/birth/f28/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/2/witness4", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f3/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f28/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m41/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m52/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f9/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f22/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f9/mother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f25/godmother", "agafja_kondratevna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member10", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m15/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m23/godmother", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/6/witness4", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-172/1837/marriage/9/witness4", "agafja_kondratevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m8/mother", "agafja_kondratevna_mescherjakova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f7/godmother", "agafja_kondratevna_mescherjakova"))

person("fedor_mihajlovich_mescherjakov",
       mention("r1:Журавкино/57-1-402/1831/birth/m16/child", "fedor_mihajlovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member13", "fedor_mihajlovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m4/deceased", "fedor_mihajlovich_mescherjakov"))

person("porfirij_mihajlovich_mescherjakov",
       mention("r1:Журавкино/57-6-181/1838/birth/m8/child", "porfirij_mihajlovich_mescherjakov"),
       mention("r1:Журавкино/57-6-181/1838/death/m10/deceased", "porfirij_mihajlovich_mescherjakov"))

person("grigorij_vasilevich_2",
       mention("r1:Журавкино/57-6-79а/1812/birth/m1/child", "grigorij_vasilevich"),
       mention("r1:Авдалово/12-1-687;part-3/1816/household/5/member7", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m27/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m46/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m8/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f19/father", "grigorij_vasilevich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member14", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-1-404/1835/death/f9/relative1", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f27/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/6/witness2", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/8/witness4", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f4/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/m2/father", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f16/godfather", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f17/godfather", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f8/godfather", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-1-406/1840/birth/m18/godfather", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f3/father", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f17/godfather", "grigorij_vasilevich"),
       mention("r1:Журавкино/57-1-409/1842/marriage/6/witness2", "grigorij_vasilevich_mescherjakov"),
       mention("r1:Журавкино/57-1-409/1842/birth/f22/godfather", "grigorij_vasilevich"))

person("evdokija_mihajlovna_4",
       mention("r1:Журавкино/57-6-148/1832/birth/f19/mother", "evdokija_mihajlovna"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/9/member15", "evdokija"),
       mention("r1:Журавкино/57-1-405/1839/birth/m2/mother", "evdokija_mihajlovna_mescherjakova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f3/mother", "evdokija_mihajlovna_mescherjakova"))
