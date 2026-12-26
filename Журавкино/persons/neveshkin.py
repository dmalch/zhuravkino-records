# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("anisja_vasilevna_neveshkina",
       mention("r1:Журавкино/57-1-400/1828/marriage/4/bride", "anisja_vasilevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/f43/mother", "anisja_vasilevna_neveshkina"),
       mention("r1:Журавкино/57-6-153/1833/birth/f27/mother", "anisja_vasilevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member6", "ksenija"),
       mention("r1:Журавкино/57-6-168/1836/birth/f7/mother", "anisja_vasilevna_neveshkina"),
       mention("r1:Журавкино/57-6-181/1838/birth/f3/mother", "anisja_vasilevna_neveshkina"),
       mention("r1:Журавкино/57-1-405/1839/birth/m27/mother", "anisja_vasilevna_neveshkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f42/mother", "anisja_vasilevna_neveshkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member5", "anisja_vasilevna"),
       reject=[Reject(Name(given="Ксения"))])

person("neonilla_andreevna_neveshkina",
       mention("r1:Журавкино/57-1-402/1831/birth/f43/child", "neonilla_andreevna_neveshkina"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member7", "neonilla_andreevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member6", "neonilla_andreevna"))

# ai: Родился 24.09.1812; в ревизии 1834 года (двор 62) ему 21 год. Ревизия 1850-го ставит ему
# ai: 24.08.1809: это день рождения другого Андрея Григорьевича, Бармина.
person("andrej_grigorevich_neveshkin",
       mention("r1:Журавкино/57-6-79а/1812/birth/m11/child", "andrej_grigorevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/4/groom", "andrej_grigorevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f43/father", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-6-153/1833/birth/f27/father", "andrej_grigorevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member5", "andrej_grigorevich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f7/father", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f3/father", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m22/godfather", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/m27/father", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-1-406/1840/marriage/11/witness2", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/witness2", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f25/godfather", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f42/father", "andrej_grigorevich_neveshkin"),
       mention("r1:Журавкино/?-?-?/1848/birth/m14/godfather", "andrej_grigorevich_nevashkin"),
       mention("r1:Журавкино/57-1-423/1849/birth/m21/godfather", "andrej_grigorevich_nevashkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member2", "andrej_grigorevich"),
       name=Name(surname="Невешкин", aliases=["Невашкин"]))

person("matrona_andreevna_neveshkina",
       mention("r1:Журавкино/57-6-168/1836/birth/f7/child", "matrona_andreevna_neveshkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member8", "matrona_andreevna"))

person("kuzma_andreevich_neveshkin",
       mention("r1:Журавкино/57-1-405/1839/birth/m27/child", "kuzma_andreevich_neveshkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member3", "kuzma_andreevich"))

person("ksenija_andreevna_neveshkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f3/child", "ksenija_andreevna_neveshkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member9", "ksenija_andreevna"))

person("grigorij_ivanovich_neveshkin",
       mention("r1:Журавкино/57-6-79а/1812/birth/m11/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m1/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f13/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f7/father", "grigorij_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/62/member1", "grigorij_ivanovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/2/witness1", "grigorij_ivanovich_neveshkin"),
       mention("r1:Журавкино/57-6-225/1841/marriage/3/witness1", "grigorij_ivanovich_neveshkin"),
       mention("r1:Журавкино/57-1-409/1842/marriage/8/relative2", "grigorij_ivanovich_neveshkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/70/member1", "grigorij_ivanovich"))
