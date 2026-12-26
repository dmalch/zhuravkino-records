# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("ksenofont_andreevich_pekamin",
       mention("r1:Журавкино/57-6-68/1809/birth/m1/child", "ksenofont_andreevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m19/relative1", "ksenofont_andreevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m28/father", "ksenofont_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member8", "ksenofont_andreevich"),
       mention("r1:Журавкино/57-1-404/1835/death/m14/relative1", "ksenofont_andreevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m11/father", "ksenofont_andreevich_pekamin"),
       mention("r1:Журавкино/57-6-181/1838/death/m12/relative1", "ksenofont_andreevich_pekamin"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member4", "ksenofont_andreevich"))

person("evdokija_semenovna_pekamina",
       mention("r1:Журавкино/57-1-402/1831/birth/m28/mother", "evdokija_semenovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/29/member9", "evdokija"),
       mention("r1:Журавкино/57-6-181/1838/birth/m11/mother", "evdokija_semenovna_pekamina"),
       mention("r1:Журавкино/12-1-1767/1850/household/32/member8", "evdokija_timofeevna"),
       name=Name(aliases=["Тимофеевна"]))

person("zahar_ksenofontovich_pekamin",
       mention("r1:Журавкино/57-6-181/1838/birth/m11/child", "zahar_ksenofontovich_pekamin"),
       mention("r1:Журавкино/57-6-181/1838/death/m12/deceased", "zahar_ksenofontovich_pekamin"))
