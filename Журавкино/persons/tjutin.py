# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import mention, person

person("kuzma_semenovich_tjutin",
       mention("r1:Журавкино/57-6-90/1816/birth/m21/child", "kuzma_semenovich"),
       mention("r1:Авдалово/12-1-1384;part-1/1834/household/10/member7", "kuzma_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/1/groom", "kuzma_semenovich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m25/father", "kuzma_semenovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m26/relative1", "kuzma_semenovich_tjutin"),
       mention("r1:Журавкино/57-1-406/1840/birth/m1/father", "kuzma_semenovich_tjutin"),
       mention("r1:Журавкино/57-6-225/1841/death/m10/deceased", "kuzma_semenovich_tjutin"))

person("avraam_kuzmich_tjutin",
       mention("r1:Журавкино/57-6-172/1837/birth/m25/child", "avraam_kuzmich"),
       mention("r1:Журавкино/57-6-181/1838/death/m26/deceased", "avraam_kuzmich_tjutin"))

person("matrona_iakimovna",
       mention("r1:Журавкино/57-6-168/1836/marriage/1/bride", "matrona_iakimovna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m25/mother", "matrona_iakimovna"),
       mention("r1:Журавкино/57-1-406/1840/birth/m1/mother", "matrona_iakimovna_tjutina"))
