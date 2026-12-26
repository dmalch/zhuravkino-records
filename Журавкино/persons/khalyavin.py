# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

# ai: Родился в 1811 году, венчан в 1832-м. Трижды крестил детей Елены Ивановны Кузнецовой: 1836
# ai: (мужская № 34), 1838 (мужская № 42) и 1841 (женская № 19) годы. Отец в записи о рождении
# ai: «Георгий», а сам он везде «Егоров»; фамилия однажды написана «Конявин».
person("sozon_georgievich_haljavin",
       mention("r1:Журавкино/57-6-76/1811/birth/m10/child", "sozon_georgievich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/15/groom", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/57-6-153/1833/birth/f18/father", "sozon_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/47/member3", "sozon_egorovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f21/father", "sozon_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m34/godfather", "sozon_egorovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f3/relative1", "sozon_egorovich"),
       mention("r1:Журавкино/57-6-172/1837/death/f4/relative1", "sozon_egorovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m31/father", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/57-6-181/1838/birth/m42/godfather", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/4/witness2", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/witness4", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f19/godfather", "sozon_egorovich_konjavin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f36/father", "sozon_egorovich_haljavin"),
       mention("r1:Журавкино/12-1-1767/1850/household/53/member2", "sozon_egorovich"),
       name=Name(aliases=["Созонт", "Егорович", "Конявин"]))

# ai: Жена Созона Егоровича Халявина с 1832 года. В записи о рождении дочери 1841 года (женская №
# ai: 36) мать названа «Матрона Иванова»: описка, и до того, и после жена у него Екатерина.
person("ekaterina_ivanovna_haljavina",
       mention("r1:Журавкино/57-6-148/1832/marriage/15/bride", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f18/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/47/member4", "ekaterina"),
       mention("r1:Журавкино/57-1-404/1835/birth/f21/mother", "ekaterina_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m31/mother", "ekaterina_ivanovna_haljavina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f36/mother", "matrona_ivanovna_haljavina"),
       mention("r1:Журавкино/12-1-1767/1850/household/53/member5", "ekaterina_ivanovna"),
       name=Name(aliases=["Матрона"]))

person("longin_sozonovich_haljavin",
       mention("r1:Журавкино/57-6-181/1838/birth/m31/child", "longin_sozonovich_haljavin"),
       mention("r1:Журавкино/12-1-1767/1850/household/53/member3", "longin_sozonovich"))
