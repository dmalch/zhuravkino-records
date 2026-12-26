# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("afanasij_stepanovich_abmashkin",
       mention("r1:Журавкино/57-6-40а/1802/birth/m7/child", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/3/groom", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f4/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-102/1821/death/f8/relative1", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f23/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f18/relative1", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m3/godfather", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m7/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-131/1829/death/m8/relative1", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m25/godfather", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m40/father", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f20/godfather", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f26/godfather", "afanasij_stepanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member7", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f16/godfather", "afanasij_stepanovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f7/father", "afanasij_stepanovich_abmashkin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f3/godfather", "afanasij_stepanovich_abmashkin"),
       mention("r1:Журавкино/57-1-405/1839/marriage/3/witness1", "afanasij_stepanovich_abmashkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member1", "afanasij_stepanovich"))

person("pafnutij_afanasievich_abmashkin",
       mention("r1:Журавкино/57-6-96/1818/birth/m11/child", "pafnutij_afanasievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member5", "pamfil_afanasievich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/12/groom", "pafnutij_gavriilovich_abmashkin"),
       mention("r1:Журавкино/57-6-181/1838/birth/f16/father", "pafnutij_afanasievich_abmashkin"),
       mention("r1:Журавкино/57-6-225/1841/birth/f9/father", "pafnutij_afanasievich_abmashkin"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member4", "pamfil_afanasievich"),
       name=Name(aliases=["Памфил", "Гавриилович"]))

person("elena_pafnutievna_abmashkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f16/child", "elena_pafnutievna_abmashkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member12", "elena_pamfilovna"),
       name=Name(aliases=["Памфиловна"]))

person("marija_semenovna_abmashkina",
       mention("r1:Журавкино/57-6-172/1837/marriage/12/bride", "marija_semenovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f16/mother", "marija_semenovna_abmashkina"),
       mention("r1:Журавкино/57-6-225/1841/birth/f9/mother", "marija_semenovna_abmashkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member11", "marija_semenovna"))

person("evdokija_afanasievna_abmashkina",
       mention("r1:Журавкино/57-6-181/1838/birth/f7/child", "evdokija_afanasievna_abmashkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member8", "evdokija_afanasievna"))

person("stepanida_ivanovna",
       mention("r1:Журавкино/57-6-90/1816/marriage/3/bride", "stepanida_ivanovna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m40/mother", "stepanida_ivanovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/71/member8", "stepanida"),
       mention("r1:Журавкино/57-6-181/1838/birth/f7/mother", "stepanida_ivanovna_abmashkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/81/member7", "stepanida_ivanovna"),
       fixed=[Name(aliases=["Стефанида"])])

# ai: «Агрипина» и «Аграфена»: крестила у Фрола Тимофеевича Шумбасова и Агафьи Гавриловны в 1839
# ai: (мужская № 22) и 1842 (женская № 14) годах.
person("agrippina_afanasievna_abmashkina",
       mention("r1:Журавкино/57-1-405/1839/birth/m22/godmother", "agrippina_afanasievna_abmashkina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f14/godmother", "agrippina_afanasievna_abmashkina"))

person("kuzma_ivanovich_abmashkin",
       mention("r1:Журавкино/57-8-87/1909/marriage/31/groom", "kuzma_ivanovich_abmashkin"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/65/person", "kuzma_ivanovich_abmashkin"))
