# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Known, Reject, mention, person

person("ivan_kuzmich_tatarov",
       mention("r1:Журавкино/57-1-402/1831/birth/m38/child", "ivan_kuzmich_tatarov"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member6", "ivan_kuzmich"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member4", "ivan_kuzmich"))

person("kuzma_ivanovich_tatarov",
       mention("r1:Журавкино/57-6-79а/1812/birth/m15/child", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/11/groom", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m38/father", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-153/1833/birth/f19/godfather", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f21/father", "kuzma_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member4", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m7/godfather", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f8/father", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-172/1837/death/f6/relative1", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-172/1837/death/f10/relative1", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-181/1838/birth/f25/father", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-1-405/1839/birth/m18/godfather", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/witness3", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-225/1841/marriage/9/witness3", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-6-225/1841/birth/f32/father", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/57-1-409/1842/birth/m11/godfather", "kuzma_ivanovich_tatarov"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member3", "kuzma_ivanovich"),
       reject=[Reject(Birth(Date(1812, 11, 28)))])

person("natalja_fedorovna_tatarova",
       mention("r1:Журавкино/57-6-124/1827/marriage/11/bride", "natalja_fedorovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m38/mother", "natalja_fedorovna_tatarova"),
       mention("r1:Журавкино/57-6-153/1833/birth/f21/mother", "natalja_fedorovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member5", "natalja"),
       mention("r1:Журавкино/57-6-168/1836/birth/f8/mother", "natalja_fedorovna_tatarova"),
       mention("r1:Журавкино/57-6-181/1838/birth/f25/mother", "natalja_fedorovna_tatarova"),
       mention("r1:Журавкино/57-6-225/1841/birth/m5/godmother", "natalja_fedorovna_tatarova"),
       mention("r1:Журавкино/57-6-225/1841/birth/f32/mother", "natalja_fedorovna_tatarova"))

person("matrona_kuzminichna_tatarova",
       mention("r1:Журавкино/57-6-168/1836/birth/f8/child", "matrona_kuzminichna_tatarova"),
       mention("r1:Журавкино/57-6-172/1837/death/f10/deceased", "matrona_kuzminichna_tatarova"))

person("konstantin_sergeevich_tatarov",
       mention("r1:Журавкино/350-2-1074/1762/household/2/member7", "konstantin_sergeevich"),
       mention("r1:Авдалово/627-298-17/1784/birth/f10/father", "konstantin_sergeevich"),
       mention("r1:Журавкино/12-1-229/1795/household/2/member5", "konstantin_sergeevich"),
       mention("r1:Журавкино/57-1-389а/1804/birth/m5/godfather", "konstantin_sergeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/37/member1", "konstantin_sergeevich"),
       mention("r1:Журавкино/57-6-172/1837/death/m28/deceased", "konstantin_sergeevich_tatarov"),
       mention("r1:Журавкино/12-1-1767/1850/household/41/member1", "konstantin_sergeevich"))

person("anastasija_kuzminichna_tatarova",
       mention("r1:Журавкино/12-1-1385/1834/household/37/member8", "anastasija_kuzminichna"),
       mention("r1:Журавкино/57-6-172/1837/death/f6/deceased", "anastasija_kuzminichna_tatarova"))

person("feodora_vasilevna_tatarova",
       mention("r1:Журавкино/57-7-81/1903/marriage/10/bride", "feodora_vasilevna_tatarova"),
       mention("r1:Журавкино/57-7-81/1906/birth/f1/mother", "feodosija_vasilevna_tjuzhina"),
       known=[Known(Birth(Date(1885, circa=True)))])

person("mihail_ivanovich_tatarov",
       mention("r1:Журавкино/57-7-81/1907/birth/f100/godfather", "mihail_ivanovich_tatarov"),
       mention("r1:Журавкино/57-7-81/1907/birth/f101/godfather", "mihail_ivanovich_tatarov"),
       mention("r1:Журавкино/57-8-87/1909/birth/m64/father", "mihail_ivanovich_tatarov"),
       mention("r1:Журавкино/57-8-87/1914/marriage/2/witness3", "mihail_ivanovich_tatarov"),
       mention("r1:Журавкино/57-4-1244/1915/marriage/21/witness2", "mihail_ivanovich_tatarov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/899/person", "mihail_ivanovich_tatarov"))

person("praskovja_vasilevna_tatarova",
       mention("r1:Журавкино/57-8-87/1909/birth/m64/mother", "praskovja_vasilevna_tatarova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/900/person", "praskovja_vasilevna_tatarova"))
