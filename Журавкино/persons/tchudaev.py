# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Baptism, Birth, Date, Death, Known, Name, Reject, mention, person

person("pavel_nikiforovich_chudaev",
       mention("r1:Авдалово/627-255-15/1773/birth/m1/child", "pavel_nikiforovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m2/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/627-298-30/1794/birth/m8/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member7", "pavel_nikiforovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/m15/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/627-298-32/1796/birth/f18/father", "pavel_nikiforovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m3/father", "pavel_nikiforovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m7/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m7/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-40а/1802/birth/m7/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-45/1803/birth/m7/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/m11/father", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m14/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m12/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-63а/1807/birth/m13/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-65/1808/birth/m16/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-1-391/1810/death/m8/relative1", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m11/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m7/godfather", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/8/witness1", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-105/1822/marriage/12/witness1", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/9/witness1", "pavel_nikiforovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/10/witness1", "pavel_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member2", "pavel_nikiforovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member1", "pavel_nikiforovich_chudajkin"),
       name=Name(surname="Чудаев", aliases=["Чудайкин", "Никифоров"]))

# ai: Вероятно, умер до 1816 года: в ревизии 1834-го (двор 91) его нет, а сыновья записаны внуками
# ai: Никифора Ивановича. Восприемник 1823 и 1837 годов — другой Егор Никифорович, Рузаев.
person("georgij_nikiforovich_chudaev",
       mention("r1:Авдалово/281-1-31/1793/birth/m1/father", "egor_nikiforovich"),
       mention("r1:Журавкино/12-1-229/1795/household/23/member8", "egor_nikiforovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/f6/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-36/1801/birth/m4/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-52/1805/birth/f1/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-63/1806/birth/m10/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f1/father", "egor_nikiforovich"),
       mention("r1:Журавкино/57-6-153/1833/death/f29/relative1", "egor_nikiforovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member20", "egor_nikiforovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member18", "egor_nikiforovich_chudajkin"),
       name=Name(given="Георгий", surname="Чудаев", aliases=["Чудайкин", "Егор"]))

person("georgij_pavlovich_chudaev",
       mention("r1:Журавкино/1049-10-85/1799/birth/m3/child", "georgij_pavlovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m18/godfather", "georgij_pavlovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m4/father", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m16/godfather", "georgij_pavlovich"),
       mention("r1:Журавкино/57-1-395/1817/marriage/7/groom", "georgij_pavlovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m17/godfather", "georgij_pavlovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/f18/father", "egor_pavlovich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m23/godfather", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m1/father", "egor_pavlovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f17/father", "georgij_pavlovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m22/godfather", "georgij_pavlovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m13/relative1", "egor_pavlovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f16/father", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m14/godfather", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-131/1829/death/f6/relative1", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f7/father", "egor_pavlovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m26/father", "egor_pavlovich_chudaev"),
       mention("r1:Журавкино/57-6-148/1832/death/m14/relative1", "egor_pavlovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member3", "egor_pavlovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m3/father", "egor_pavlovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f11/godfather", "egor_pavlovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/relative1", "egor_pavlovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/4/witness1", "egor_pavlovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member2", "egor_pavlovich_chudajkin"),
       name=Name(surname="Чудаев", aliases=["Чудайкин", "Егор"]))

person("aleksej_egorovich_chudaev",
       mention("r1:Журавкино/57-6-63/1806/birth/m10/child", "aleksej_egorovich"),
       mention("r1:Журавкино/57-1-397/1823/marriage/3/groom", "aleksej_georgievich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m16/father", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m9/father", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f7/godfather", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m19/godfather", "aleksej_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member14", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m13/father", "aleksej_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-168/1836/birth/f17/godfather", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m31/godfather", "aleksej_egorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m18/godfather", "aleksej_egorovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f2/father", "aleksej_egorovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/death/f7/relative1", "aleksej_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f28/godfather", "aleksej_egorovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member12", "aleksej_egorovich_chudajkin"),
       name=Name(surname="Чудаев", aliases=["Чудайкин", "Георгиевич"]))

person("foka_egorovich_chudaev",
       mention("r1:Журавкино/57-6-148/1832/birth/m26/child", "foka_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-148/1832/death/m14/deceased", "foka_egorovich"),
       name=Name(aliases=["Чудайкин"]))

person("ivan_mihajlovich_chudaev",
       mention("r1:Журавкино/57-6-225/1841/birth/m17/child", "ivan_mihajlovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member5", "ivan_mihajlovich_chudajkin"),
       name=Name(aliases=["Чудайкин"]))

person("ivan_mihajlovich_2_chudaev",
       mention("r1:Журавкино/12-1-1767/1850/household/105/member6", "ivan_mihajlovich_chudajkin"),
       name=Name(surname="Чудаев", aliases=["Чудайкин"]))

person("vasilij_egorovich_chudaev",
       mention("r1:Журавкино/57-1-404/1835/birth/m3/child", "vasilij_egorovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member10", "vasilij_egorovich_chudajkin"),
       name=Name(aliases=["Чудайкин"]))

# ai: Родился 23.10.1812 (мужская № 13); та же дата стоит в ревизии 1850 года (двор 82). Отец в
# ai: записи о рождении назван «Фрол Никифоров», в ревизиях 1834 (двор 72) и 1850 годов он «Фрол
# ai: Никитин». Отчество Дмитрия пишут «Фролов», дважды в 1842 году — «Фралов».
person("dmitrij_florovich_chudaev",
       mention("r1:Журавкино/57-6-79а/1812/birth/m13/child", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/10/groom", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m8/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m16/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m47/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m9/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/72/member4", "dmitrij_florovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f1/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f18/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m29/father", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-6-168/1836/birth/f24/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f12/godfather", "dmitrij_florovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m7/relative1", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m12/father", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f39/godfather", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m29/godfather", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m19/godfather", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m2/godfather", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f6/godfather", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m8/father", "dmitrij_florovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/82/member2", "dmitrij_florovich"),
       name=Name(surname="Чудаев", aliases=["Фролович", "Чудайкин"]))

person("david_dmitrievich_chudaev",
       mention("r1:Журавкино/57-1-405/1839/birth/m12/child", "david_dmitrievich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/82/member3", "david_dmitrievich"),
       known=[Known(Name(surname="Чудаев"), Baptism(Date(1839, 8, 1), place="Журавкино"), Death(Date(1911, 12, 7), place="Журавкино"))])

person("vasilij_alekseevich_chudaev",
       mention("r1:Журавкино/57-6-168/1836/birth/m13/child", "vasilij_alekseevich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member16", "vasilij_alekseevich_chudajkin"),
       name=Name(aliases=["Чудайкин"]))

# ai: Родился в 1814 году: 20 лет в ревизии 1834-го. Восприемник 1841 года (женская № 10); фамилию
# ai: пишут и «Чудакин».
person("mihail_matveevich_chudaev",
       mention("r1:Журавкино/12-1-1385/1834/household/52/member10", "mihail_matveevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f11/father", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-6-172/1837/death/f7/relative1", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m1/father", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f39/father", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f43/godfather", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f10/godfather", "mihail_matveevich_chudakin"),
       mention("r1:Журавкино/57-6-225/1841/death/f10/relative1", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m33/godfather", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m2/father", "mihail_matveevich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member3", "mihail_matveevich"),
       name=Name(aliases=["Чудайкин", "Чудакин"]))

person("vasilij_jakovlevich_chudaev",
       mention("r1:Журавкино/57-6-90/1816/birth/m3/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m14/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/13/groom", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f22/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-105/1822/birth/m28/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m21/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m1/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m4/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m12/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m18/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m26/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m17/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f30/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-134/1830/death/f7/relative1", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f38/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f22/father", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m12/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m16/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f8/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m34/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member4", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f12/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f14/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f22/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f11/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m28/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m9/father", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-6-172/1837/birth/f6/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m29/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m1/godfather", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/f23/godfather", "vasilij_jakovlevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f2/godfather", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f36/godfather", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m28/father", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m20/godfather", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f36/godfather", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/relative1", "vasilij_jakovlevich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member2", "vasilij_jakovlevich"))

person("makar_efimovich_chudaev",
       mention("r1:Журавкино/57-6-172/1837/birth/m4/child", "makar_efimovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member3", "makar_efimovich"))

person("efim_prohorovich_chudaev",
       mention("r1:Журавкино/57-1-393/1814/birth/m1/child", "efim_prohorovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/5/groom", "efim_prohorovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f11/godfather", "efim_prohorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/12/member5", "efim_prokopievich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m4/father", "efim_prohorovich_chudaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/m17/father", "efim_prohorovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/death/m13/relative1", "efim_prohorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f21/father", "efim_prohorovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/12/member2", "efim_prokopievich"),
       name=Name(aliases=["Прокофьевич", "Прокопиевич"]))

person("ivan_mihajlovich_chudaev_2",
       mention("r1:Журавкино/57-6-181/1838/birth/m1/child", "ivan_mihajlovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member4", "ivan_mihajlovich"))

person("petr_dmitrievich_chudaev",
       mention("r1:Журавкино/57-6-168/1836/birth/m29/child", "petr_dmitrievich_chudaev"),
       mention("r1:Журавкино/57-6-181/1838/death/m7/deceased", "petr_dmitrievich_chudaev"))

# ai: Чудаев, отец Никифора, жениха 1840 года (№ 12).
person("maksim_gavriilovich",
       mention("r1:Журавкино/57-1-389а/1804/birth/m13/child", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-100/1820/marriage/7/groom", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m28/father", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-118/1826/death/f10/relative1", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m29/father", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/10/witness2", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f18/father", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f3/father", "maksim_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member12", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m11/father", "maksim_gavriilovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/12/relative1", "maksim_gavriilovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member1", "maksim_gavriilovich"))

person("neofit_vasilevich",
       mention("r1:Журавкино/57-6-114/1824/birth/m21/child", "mefodij_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/79/member8", "nefed_vasilevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m13/godfather", "mefodij_vasilevich"),
       mention("r1:Журавкино/57-6-225/1841/birth/m40/godfather", "mefodij_vasilevich_chudaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/17/groom", "mefodij_vasilevich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/89/member3", "nefed_vasilevich"),
       mention("r1:Журавкино/57-6-441/1860/birth/f33/godfather", "mefodij_vasilevich_chudaev"),
       name=Name(aliases=["Неофит", "Нефед"]))

# ai: Чудаев, внук Матвея Михайловича; Савва и Савелий в разных записях, фамилию пишут и «Чудайкин».
# ai: Родился 13.04.1831 (мужская № 15), крещён 18.04; в ревизии 1850 года (двор 59) описка в
# ai: месяце, 13.08.
person("savva_fedorovich",
       mention("r1:Журавкино/57-1-402/1831/birth/m15/child", "savva_fedorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member9", "savelij_fedorovich"),
       mention("r1:Журавкино/57-1-423/1849/marriage/8/groom", "savelij_fedorovich_chudajkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/59/member6", "savelij_fedorovich"),
       mention("r1:Журавкино/57-6-367/1853/birth/f7/father", "savelij_fedorovich_chudaev"),
       mention("r1:Журавкино/57-6-378/1854/birth/m12/father", "savelij_fedorovich_chudaev"),
       mention("r1:Журавкино/57-6-378/1854/marriage/8/witness4", "savelij_fedorovich_chudaev"),
       mention("r1:Журавкино/57-1-425а/1856/birth/m4/godfather", "savelij_fedorovich_chudajkin"),
       mention("r1:Журавкино/57-6-450/1861/birth/f10/father", "savelij_fedorovich"),
       name=Name(given="Савелий", surname="Чудаев", aliases=["Савва", "Чудайкин"]),
       reject=[Reject(Birth(Date(1831, 8, 13)))])

person("mihail_egorovich",
       mention("r1:Журавкино/57-6-105/1822/birth/m1/child", "mihail_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/91/member9", "mihail_egorovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/groom", "mihail_egorovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m17/father", "mihail_egorovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/105/member4", "mihail_egorovich_chudajkin"),
       name=Name(surname="Чудаев", aliases=["Чудайкин"]))

# ai: Чудаев, венчан в 1840 году (№ 12), 18 лет. В ревизии 1850-го (двор 49) записан сыном Максима
# ai: Гаврииловича, 26 лет.
person("nikifor_maksimovich",
       mention("r1:Журавкино/12-1-1385/1834/household/43/member14", "nikifor_maksimovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/12/groom", "nikifor_maksimovich_chudaev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m39/father", "nikifor_maksimovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member2", "nikifor_maksimovich"))

person("grigorij_vasilevich_chudaev",
       mention("r1:Журавкино/57-6-367/1853/birth/m24/godfather", "grigorij_vasilevich_chudaev"),
       mention("r1:Журавкино/57-1-431/1855/birth/f27/godfather", "grigorij_vasilevich_chudaev"))

person("moisej_efimovich_chudaev",
       mention("r1:Журавкино/57-1-405/1839/birth/m17/child", "moisej_efimovich_chudaev"),
       mention("r1:Журавкино/57-1-406/1840/death/m13/deceased", "moisej_efimovich_chudaev"))

# ai: Родился 18.11.1841 (мужская № 39); та же дата стоит в ревизии 1850 года (двор 49).
person("stepan_nikiforovich_chudaev",
       mention("r1:Журавкино/57-6-225/1841/birth/m39/child", "stepan_nikiforovich_chudaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/49/member3", "stepan_nikiforovich"))
