# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("agafja_kapitonovna_chepaeva",
       mention("r1:Журавкино/57-1-402/1831/marriage/5/bride", "agafja_kapitonovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m20/mother", "agafja_kapitonovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member19", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m33/mother", "agafja_kapitonovna_chepaeva"),
       mention("r1:Журавкино/57-6-181/1838/birth/m16/mother", "agafja_kapitonovna_chepaeva"),
       mention("r1:Журавкино/57-1-405/1839/birth/f30/mother", "agafja_kapitonovna_chapaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f17/mother", "agafja_kapitonovna_chapaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/43/member5", "agafja_konstantinovna_chepaeva"),
       name=Name(surname="Чепаева", aliases=["Константиновна", "Чапаева"]))

# ai: Фамилию пишут «Чапаев» и «Чепаев». Венчан в 1816 году с Еленой Антоновной, отец с 1822 по 1842
# ai: год; в ревизии 1850 года (двор 44) выбыл: умер в 1848-м.
person("ivan_ilich_chepaev",
       mention("r1:Журавкино/57-6-90/1816/marriage/11/groom", "ivan_ilich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f19/father", "ivan_ilich"),
       mention("r1:Журавкино/57-6-124/1827/death/f1/relative1", "ivan_ilich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f39/father", "ivan_ilich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m29/father", "ivan_ilich"),
       mention("r1:Журавкино/57-6-148/1832/death/m9/relative1", "ivan_ilich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m6/father", "ivan_ilich_chepaev"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member2", "ivan_ilich"),
       mention("r1:Журавкино/57-1-404/1835/death/m23/relative1", "ivan_ilich_chepaev"),
       mention("r1:Журавкино/57-6-181/1838/birth/f20/relative1", "ivan_ilich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/7/witness3", "ivan_ilich_chepaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/2/witness2", "ivan_ilich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m11/father", "ivan_ilich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/death/m4/relative1", "ivan_ilich_chapaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member1", "ivan_ilich_chepaev"),
       name=Name(surname="Чепаев", aliases=["Чапаев"]))

person("ivan_ilich_2_chapaev",
       mention("r1:Журавкино/57-6-105/1822/marriage/1/groom", "ivan_ilich"),
       mention("r1:Журавкино/57-6-114/1824/birth/f37/father", "ivan_ilich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f6/father", "ivan_ilich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f21/father", "ivan_ilich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f7/father", "ivan_ilich"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member8", "ivan_ilich"),
       mention("r1:Журавкино/57-1-404/1835/death/f1/relative1", "ivan_ilich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f6/father", "ivan_ilich_chepaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member7", "ivan_ilich_chepaev"),
       name=Name(surname="Чепаев", aliases=["Чапаев"]))

# ai: Жена Ивана Ильича Чепаева, он же Чапаев; в ревизии 1850 года (двор 44) ей 48 лет.
person("elena_antonovna_chepaeva",
       mention("r1:Журавкино/57-6-90/1816/marriage/11/bride", "elena_antonovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f29/godmother", "elena_antonovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/12/witness4", "elena_antonovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m6/mother", "elena_antonovna_chepaeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member3", "elena"),
       mention("r1:Журавкино/57-6-181/1838/birth/f20/godmother", "elena_antonovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m11/mother", "elena_antonovna_chapaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member2", "elena_antonovna_chepaeva"),
       name=Name(surname="Чепаева", aliases=["Чапаева"]))

person("efim_efimovich_chepaev",
       mention("r1:Журавкино/57-6-80/1813/birth/m20/child", "efim_efimovich"),
       mention("r1:Журавкино/57-1-402/1831/marriage/5/groom", "efim_efimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m20/father", "efim_efimovich"),
       mention("r1:Журавкино/57-6-153/1833/death/m21/relative1", "efim_efimovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member18", "efim_efimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m21/godfather", "efim_efimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m33/father", "efim_efimovich_chepaev"),
       mention("r1:Журавкино/57-6-168/1836/birth/m27/godfather", "efim_efimovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/f13/godfather", "efim_efimovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m16/father", "efim_efimovich_chapaev"),
       mention("r1:Журавкино/57-6-181/1838/death/m20/relative1", "efim_efimovich_chepaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f40/godfather", "efim_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f30/father", "efim_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f17/father", "efim_efimovich_chapaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/43/member3", "efim_efimovich_chepaev"),
       name=Name(surname="Чепаев", aliases=["Чапаев"]),
       reject=[Reject(Birth(Date(1813, 11, 10)))])

person("taras_ivanovich_chepaev",
       mention("r1:Журавкино/57-6-153/1833/birth/m6/child", "taras_ivanovich_chepaev"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member5", "taras_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/death/m23/deceased", "taras_ivanovich_chepaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member6", "taras_ivanovich_chepaev"),
       name=Name(aliases=["Чапаев"]))

person("efrosinija_vasilevna_chepaeva",
       mention("r1:Журавкино/57-6-105/1822/marriage/1/bride", "efrosinija_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member9", "efrosinija_ivanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f6/mother", "efrosinija_vasilevna_chepaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member10", "efrosinija_vasilevna_chepaeva"),
       name=Name(aliases=["Чапаева", "Ивановна"]))

person("evdokija_ivanovna_chepaeva",
       mention("r1:Журавкино/57-6-168/1836/birth/f6/child", "evdokija_ivanovna_chepaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member12", "evdokija_ivanovna_chepaeva"),
       name=Name(surname="Чепаева", aliases=["Чапаева"]))

person("praskovja_ivanovna_3",
       mention("r1:Журавкино/57-1-400/1828/birth/f39/child", "praskovja_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member3", "praskovja_ivanovna_chepaeva"))

person("kuzma_petrovich",
       mention("r1:Журавкино/57-1-404/1835/birth/m27/child", "kuzma_petrovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/43/member2", "kuzma_petrovich_chepaev"))

person("elena_ivanovna_3",
       mention("r1:Журавкино/57-6-131/1829/birth/f21/child", "elena_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/39/member12", "elena_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/44/member11", "elena_ivanovna_chepaeva"))

# ai: Трижды крестила у Илариона Платоновича Фокина: 1852 (мужская № 17), 1855 (женская № 8) и 1859
# ai: (мужская № 13). В одной из записей «Чижаева» — описка.
person("evdokija_efimovna_chepaeva",
       mention("r1:Журавкино/57-1-425а/1852/birth/m17/godmother", "evdokija_efimovna_chepaeva"),
       mention("r1:Журавкино/57-1-431/1855/birth/f8/godmother", "evdokija_efimovna_chizhaeva"),
       mention("r1:Журавкино/57-1-434/1859/birth/m13/godmother", "evdokija_efimovna_chepaeva"),
       mention("r1:Журавкино/57-6-498/1866/birth/f17/godmother", "evdokija_efimovna_chepaeva"),
       name=Name(aliases=["Чижаева"]))

# ai: Дочь Ефима Ефимовича и Агафьи Капитоновны: родилась 20.07.1839, в ревизии 1850 года «Авдотья»,
# ai: 10 лет.
person("evdokija_efimovna_chepaeva_1839",
       mention("r1:Журавкино/57-1-405/1839/birth/f30/child", "evdokija_efimovna_chapaeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/43/member6", "evdokija_efimovna_chepaeva"),
       name=Name(surname="Чепаева", maiden="Чепаева", aliases=["Чапаева"]))
