# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

# ai: Родился в 1807 году. Четырежды крестил у Перфила Ивановича и Акилины Григорьевны Барминых:
# ai: 1824 (мужская № 27), 1831 (мужская № 34), 1835 (мужская № 20) и 1840 годы.
person("rodion_grigorevich_matkov",
       mention("r1:Журавкино/57-6-63а/1807/birth/m5/child", "grigorevich"),
       mention("r1:Журавкино/57-6-114/1824/birth/m27/godfather", "rodion_grigorevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m8/father", "rodion_grigorevich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/5/witness2", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m34/godfather", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m39/relative1", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m47/father", "rodion_grigorevich"),
       mention("r1:Журавкино/57-6-148/1832/death/m7/relative1", "rodion_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member2", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f1/father", "rodion_grigorevich_matkov"),
       mention("r1:Журавкино/57-1-404/1835/marriage/4/witness2", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m20/godfather", "rodion_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f24/father", "rodion_grigorevich"),
       mention("r1:Журавкино/57-1-406/1840/birth/f2/godfather", "rodion_grigorevich_matkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member1", "rodion_grigorevich"))

person("varvara_emeljanovna_matkova",
       mention("r1:Журавкино/57-1-402/1831/birth/m39/godmother", "irina_emeljanovna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/3/witness4", "varvara_emeljanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/22/member3", "varvara"),
       mention("r1:Журавкино/57-1-404/1835/birth/f1/mother", "varvara_emeljanovna_matkova"),
       mention("r1:Журавкино/57-1-404/1835/marriage/8/witness4", "varvara_emeljanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f24/mother", "varvara_emeljanovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/23/member11", "varvara_emeljanovna"),
       reject=[Reject(Name(given="Ирина"))])
