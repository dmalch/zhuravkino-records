# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

# ai: Родился в 1801 году. Трижды крестил у Сергея Ивановича и Юлианы Герасимовны Нокиных: 1836
# ai: (женская № 15), 1839 (женская № 23) и 1841 (мужская № 23) годы. Фамилию его писали по-разному:
# ai: «Гараскин» (1838, женская № 14), «Гаршков» (1839, женская № 23), «Храмой» (1841, мужская №
# ai: 13).
person("emeljan_fedotovich_geraskin",
       mention("r1:Журавкино/57-6-36/1801/birth/m9/child", "emeljan_fedotovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f8/godfather", "emeljan_fedotovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m10/father", "emeljan_fedotovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/13/member2", "emeljan_fedotovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m24/father", "emeljan_fedotovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f15/godfather", "emeljan_fedotovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f14/father", "emeljan_fedotovich_geraskin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f23/godfather", "emeljan_fedotovich_gorshkov"),
       mention("r1:Журавкино/57-6-225/1841/birth/m23/godfather", "emeljan_fedotovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member2", "emeljan_fedotovich"),
       name=Name(aliases=["Горшков"]),
       reject=[Reject(Birth(Date(1802, 6, 2)))])

person("agafja_mihajlovna_geraskina",
       mention("r1:Журавкино/57-6-80/1813/birth/f4/child", "agafja_ivanovna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f5/godmother", "agafja_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m10/mother", "agafja_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/13/member3", "agafja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m24/mother", "agafja_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f14/mother", "agafja_mihajlovna_geraskina"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member3", "agafja_ivanovna"),
       reject=[Reject(Name(patronymic="Михайловна"))])

person("mavra_emeljanovna_geraskina",
       mention("r1:Журавкино/57-6-181/1838/birth/f14/child", "mavra_emeljanovna_geraskina"),
       mention("r1:Журавкино/12-1-1767/1850/household/13/member7", "marfa_emeljanovna"),
       name=Name(aliases=["Марфа"]))
