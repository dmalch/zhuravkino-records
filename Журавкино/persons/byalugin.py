# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Date, Death, Known, Name, Reject, mention, person

person("anastasija_hristoforovna_bjalugina",
       mention("r1:Журавкино/57-6-124/1827/marriage/5/bride", "anastasija_nikiforovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f36/mother", "anastasija_hristoforovna_bjalugina"),
       mention("r1:Журавкино/57-6-153/1833/birth/f6/mother", "anastasija_hristoforovna_bjalugina"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member10", "anastasija"),
       mention("r1:Журавкино/57-1-404/1835/birth/f26/mother", "anastasija_hristoforovna_bjalugina"),
       mention("r1:Журавкино/57-6-181/1838/birth/f5/mother", "anastasija_hristoforovna_bjalugina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m24/mother", "anastasija_hristoforovna_bjalugina"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member8", "anastasija_hristoforovna"),
       name=Name(aliases=["Никифоровна"]))

person("iakim_filippovich_bjalugin",
       mention("r1:Журавкино/57-1-397/1823/birth/m15/father", "iakim_filippovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m14/father", "iakim_filippovich_bjalugin"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member4", "iakim_filippovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/9/relative2", "iakim_filippovich_bjalugin"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member1", "iakim_filippovich"))

person("ivan_filippovich_bjalugin",
       mention("r1:Журавкино/57-6-45/1803/birth/m6/child", "ivan_filippovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/5/groom", "ivan_filippovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f6/father", "ivan_filippovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f34/father", "ivan_filippovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f36/father", "ivan_filippovich_bjalugin"),
       mention("r1:Журавкино/57-1-402/1831/death/f18/relative1", "ivan_filippovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f6/father", "ivan_filippovich_bjalugin"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member9", "ivan_filippovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f26/father", "ivan_feofilaktovich_bjalugin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f5/father", "ivan_filippovich_bjalugin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m24/father", "ivan_filippovich_bjalugin"),
       mention("r1:Журавкино/57-6-225/1841/death/f24/relative1", "ivan_filippovich_bjalugin"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member5", "ivan_filippovich"),
       reject=[Reject(Name(patronymic="Феофилактович"))])

# ai: Жена Акима Филипповича Бялугина. Отчество в книгах расходится: «Ивановна» в записи о рождении
# ai: сына Федота (1833, мужская № 14), «Климова» в ревизии 1850 года (двор 54). Принято ревизское.
# ai: Запись 1853 года (женская № 39), по-видимому, о другой Евдокии Ивановне, жене Антона
# ai: Михайловича Сямина.
person("evdokija_ivanovna_bjalugina",
       mention("r1:Журавкино/57-6-153/1833/birth/m14/mother", "evdokija_ivanovna_bjalugina"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member5", "evdokija"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member6", "evdokija_klimentovna"),
       mention("r1:Журавкино/57-6-367/1853/birth/f39/mother", "evdokija_ivanovna_sjamina"),
       name=Name(patronymic="Климентовна", aliases=["Сямина", "Ивановна"]))

person("natalja_ivanovna_bjalugina",
       mention("r1:Журавкино/57-1-402/1831/birth/f36/child", "natalja_ivanovna_bjalugina"),
       mention("r1:Журавкино/57-1-402/1831/death/f18/deceased", "natalja_ivanovna"))

person("irina_ivanovna_bjalugina",
       mention("r1:Журавкино/57-6-153/1833/birth/f6/child", "irina_ivanovna_bjalugina"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member12", "irina_ivanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member12", "irina_ivanovna"))

person("fedot_iakimovich_bjalugin",
       mention("r1:Журавкино/57-6-153/1833/birth/m14/child", "fedot_iakimovich_bjalugin"),
       mention("r1:Журавкино/12-1-1385/1834/household/48/member8", "fedot_iakimovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member4", "fedot_iakimovich"),
       known=[Known(Name(aliases=["Акимович"]), Death(Date(1852, 7, 12, range='after')))])

person("glikerija_ivanovna_bjalugina",
       mention("r1:Журавкино/57-1-404/1835/birth/f26/child", "glikerija_ivanovna_bjalugina"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member13", "glikerija_ivanovna"),
       name=Name(aliases=["Лука"]))

# ai: Сын Ивана Филипповича Бялугина; в ревизии 1850 года (двор 54) записан при отце без фамилии.
person("dmitrij_ivanovich_baltanov",
       mention("r1:Журавкино/57-1-405/1839/birth/m24/child", "dmitrij_ivanovich_bjalugin"),
       mention("r1:Журавкино/12-1-1767/1850/household/54/member9", "dmitrij_ivanovich"))

# ai: Дочь Ивана Филипповича Бялугина: родилась 8.02.1838, умерла 4.11.1841, «3 года».
person("evdokija_ivanovna_bjalugina_1838",
       mention("r1:Журавкино/57-6-181/1838/birth/f5/child", "evdokija_ivanovna_bjalugina"),
       mention("r1:Журавкино/57-6-225/1841/death/f24/deceased", "evdokija_ivanovna"))
