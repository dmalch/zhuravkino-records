# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ivan_gavriilovich_boldankov",
       mention("r1:Журавкино/627-298-32/1796/birth/m4/child", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/8/groom", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-79а/1812/birth/m4/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-100/1820/death/m19/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-102/1821/birth/f20/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f16/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/m37/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-124/1827/death/m3/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f3/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/f28/father", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-400/1828/death/f10/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/f43/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-148/1832/death/f12/relative1", "ivan_gavriilovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member2", "ivan_gavriilovich"),
       mention("r1:Журавкино/57-6-181/1838/death/m15/relative1", "ivan_gavriilovich_baldankov"),
       mention("r1:Журавкино/57-6-181/1838/birth/m39/father", "ivan_gavriilovich_baldankov"),
       mention("r1:Журавкино/57-6-181/1838/birth/m40/father", "ivan_gavriilovich_baldankov"),
       mention("r1:Журавкино/57-1-405/1839/death/m7/relative1", "ivan_gavriilovich_boldankov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/relative2", "ivan_gavriilovich_boldankov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f16/father", "ivan_gavriilovich_boldankov"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member1", "ivan_gavriilovich"),
       name=Name(surname="Болданков", aliases=["Балданков", "Боданков"]))

person("vasilij_vasilevich_boldankov",
       mention("r1:Журавкино/57-6-80/1813/birth/m6/child", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/3/groom", "vasilij_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/43/member18", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m7/father", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-6-168/1836/death/m6/relative1", "vasilij_vasilevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/5/witness3", "vasilij_vasilevich_boldankov"),
       mention("r1:Журавкино/12-1-1767/1850/household/48/member10", "vasilij_vasilevich"))

# ai: Во всех записях «Карповна», только в 1835 году «Ивановна».
person("vassa_karpovna_boldankova",
       mention("r1:Журавкино/12-1-1385/1834/household/43/member3", "vasilisa"),
       mention("r1:Журавкино/57-1-404/1835/birth/m14/mother", "vassa_ivanovna_kemaeva"),
       mention("r1:Журавкино/57-6-181/1838/birth/m39/mother", "vassa_karpovna_baldankova"),
       mention("r1:Журавкино/57-6-181/1838/birth/m40/mother", "vassa_karpovna_baldankova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f16/mother", "vassa_karpovna_boldankova"),
       mention("r1:Журавкино/57-1-413/1845/birth/m20/mother", "vassa_karpovna_baldankova"),
       name=Name(given="Василиса", patronymic="Карповна", surname="Болданкова", aliases=["Васса", "Балданкова", "Ивановна"]))

person("elena_sergeevna_naumkina",
       mention("r1:Журавкино/57-8-87/1909/marriage/12/bride", "elena_sergeevna_boldankova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/487/person", "elena_sergeevna_naumkina"))
