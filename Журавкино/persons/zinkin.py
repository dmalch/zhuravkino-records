# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, Residence, mention, person

person("emeljan_egorovich_zinkin",
       mention("r1:Журавкино/12-1-229/1795/household/23/member43", "emeljan_egorovich"),
       mention("r1:Журавкино/1049-10-85/1799/birth/m4/godfather", "emeljan_egorovich"),
       mention("r1:Журавкино/1049-10-90/1800/birth/f1/father", "emeljan_egorovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/f2/father", "emeljan_egorovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m14/father", "emeljan_egorovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member1", "emeljan_egorovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m29/deceased", "emeljan_egorovich_zinkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member1", "emeljan_egorovich"))

person("anna_ivanovna_zinkina",
       mention("r1:Журавкино/57-6-96/1818/birth/f11/godmother", "anna_ivanovna"),
       mention("r1:Журавкино/57-6-100/1820/birth/f16/godmother", "anna_ivanovna"),
       mention("r1:Журавкино/57-6-105/1822/birth/f12/godmother", "anna_ivanovna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f37/godmother", "anna_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f33/godmother", "anna_ivanovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f24/mother", "anna_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member7", "anna"),
       mention("r1:Журавкино/57-6-168/1836/birth/m2/mother", "anna_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f33/mother", "anna_ivanovna_zinkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f12/mother", "anna_ivanovna_zinkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member3", "anna_ivanovna"),
       fixed=[Residence("Авдалово")])

person("anton_emeljanovich_zinkin",
       mention("r1:Журавкино/57-1-402/1831/birth/m3/father", "anton_emeljanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f33/relative1", "anton_emeljanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m32/godfather", "anton_emeljanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f24/father", "anton_emeljanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/4/member6", "anton_emeljanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m2/father", "anton_emeljanovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m17/relative1", "anton_emeljanovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m25/relative1", "anton_emeljanovich_zinkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f33/father", "anton_emeljanovich_zinkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f12/father", "anton_emeljanovich_zinkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/witness2", "anton_emeljanovich_zinkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member2", "anton_emeljanovich"))

person("justina_antonovna_zinkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f33/child", "justina_antonovna_zinkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/4/member8", "justina_antonovna"))

person("ermolaj_antonovich",
       mention("r1:Журавкино/57-6-168/1836/birth/m2/child", "ermil_antonovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m25/deceased", "ermolaj_antonovich_zinkin"),
       reject=[Reject(Name(given="Ермил"))])
