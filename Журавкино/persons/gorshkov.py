# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, mention, person

person("juliana_andreevna_shumarina",
       mention("r1:Журавкино/57-6-148/1832/birth/f5/mother", "juliana_andreevna_shumarina"),
       mention("r1:Журавкино/12-1-1385/1834/household/19/member14", "juliana"),
       mention("r1:Журавкино/57-1-404/1835/birth/m4/mother", "juliana_andreevna_gorshkova"),
       mention("r1:Журавкино/57-6-172/1837/birth/m26/mother", "juliana_andreevna_gorshkova"),
       mention("r1:Журавкино/57-1-409/1842/birth/m10/mother", "juliana_andreevna_garshkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/20/member7", "juliana_avraamovna"),
       name=Name(aliases=["Горшкова", "Авраамовна", "Гаршкова"]))

person("gerasim_semenovich_shumarin",
       mention("r1:Журавкино/57-1-404/1835/birth/m4/child", "gerasim_semenovich_gorshkov"),
       mention("r1:Журавкино/57-6-168/1836/death/m2/deceased", "gerasim_semenovich_gorshkov"))

person("evdokija_ivanovna_shlepina",
       mention("r1:Журавкино/57-6-367/1853/marriage/10/bride", "evdokija_ivanovna_gorshkova"))
