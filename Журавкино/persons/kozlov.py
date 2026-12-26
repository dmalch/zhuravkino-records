# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("praskovja_potapovna_kozlova",
       mention("r1:Журавкино/12-1-229/1795/household/55/member9", "praskovja_potapovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member3", "praskovja_potapovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member8", "praskovja_potapovna_kozlova"))

person("grigorij_potapovich_kozlov",
       mention("r1:Журавкино/57-1-389а/1804/birth/m1/child", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f25/father", "grigorij_potapovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/m14/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/5/witness1", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f47/father", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/12/witness2", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-131/1829/death/f1/relative1", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f15/father", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m17/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/m19/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f7/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m17/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m35/father", "grigorij_potapovich_kozlov"),
       mention("r1:Журавкино/57-6-153/1833/birth/f13/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m25/godfather", "grigorij_potapovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member4", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/1/witness1", "grigorij_potapovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m13/father", "grigorij_potapovich_kozlov"),
       mention("r1:Журавкино/57-6-172/1837/marriage/15/witness1", "grigorij_potapovich"),
       mention("r1:Журавкино/57-1-406/1840/birth/f9/father", "grigorij_potapovich_kozlov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f23/godfather", "grigorij_potapovich_kozlov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f26/godfather", "grigorij_potapovich_kozlov"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member1", "grigorij_potapovich_kozlov"),
       reject=[Reject(Birth(Date(1804, 1, 25)))])

person("darja_grigorevna_kozlova",
       mention("r1:Журавкино/57-6-134/1830/birth/f15/child", "darja_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member9", "darja_grigorevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member6", "darja_grigorevna_kozlova"),
       mention("r1:Журавкино/57-1-426/1851/birth/f6/godmother", "darja_grigorevna_kozlova"))

person("mihail_grigorevich_kozlov",
       mention("r1:Журавкино/57-6-148/1832/birth/m35/child", "mihail_grigorevich_kozlov"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member6", "mihail_grigorevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member2", "mihail_grigorevich_kozlov"),
       reject=[Reject(Birth(Date(1832, 11, 29)))])

person("evdokija_klimentovna_kozlova",
       mention("r1:Журавкино/57-6-148/1832/birth/m35/mother", "evdokija_klimentovna_kozlova"),
       mention("r1:Журавкино/12-1-1385/1834/household/50/member5", "evdokija"),
       mention("r1:Журавкино/57-6-172/1837/birth/m13/mother", "praskovja_klimentovna_kozlova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f9/mother", "evdokija_klimentovna_kozlova"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member5", "evdokija_klimentovna_kozlova"),
       reject=[Reject(Name(given="Прасковья"))])

person("ivan_grigorevich_kozlov",
       mention("r1:Журавкино/57-6-172/1837/birth/m13/child", "ivan_grigorevich_kozlov"),
       mention("r1:Журавкино/12-1-1767/1850/household/56/member3", "ivan_grigorevich_kozlov"))

person("marfa_vasilevna_kozlova",
       mention("r1:Журавкино/57-6-367/1853/birth/m24/mother", "marfa_vasilevna_kozlova"),
       mention("r1:Журавкино/57-1-431/1855/birth/f27/mother", "marfa_vasilevna_kozlova"),
       mention("r1:Журавкино/57-6-441/1860/birth/f33/mother", "marfa_vasilevna_kozlova"))

person("mihail_grigorevich_kozlov_2",
       mention("r1:Журавкино/57-6-367/1853/birth/m24/father", "mihail_grigorevich_kozlov"),
       mention("r1:Журавкино/57-1-431/1855/birth/f27/father", "mihail_grigorevich_kozlov"),
       mention("r1:Журавкино/57-6-441/1860/birth/f33/father", "mihail_grigorevich_kozlov"))

person("anastasija_grigorevna_kozlova",
       mention("r1:Журавкино/57-6-181/1838/birth/m12/godmother", "anastasija_grigorevna_kozlova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f44/godmother", "anastasija_grigorevna_kozlova"))
