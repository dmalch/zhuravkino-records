# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Residence, mention, person

person("ivan_efimovich_chapaev",
       mention("r1:Журавкино/57-6-181/1838/birth/m16/child", "ivan_efimovich_chapaev"),
       mention("r1:Журавкино/57-6-181/1838/death/m20/deceased", "ivan_efimovich_chepaev"),
       name=Name(aliases=["Чепаев"]))

person("makrina_fominichna",
       mention("r1:Журавкино/57-6-124/1827/marriage/8/bride", "makrina_fominichna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f12/mother", "makrina_pahomovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m27/mother", "makrina_fominichna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f5/mother", "makrina_fominichna_chapaeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m21/mother", "makrina_fominichna_chapaeva"),
       name=Name(aliases=["Фоминична"]),
       fixed=[Residence("Журавкино")])

person("petr_efimovich",
       mention("r1:Журавкино/57-6-124/1827/marriage/8/groom", "petr_efimovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f12/father", "petr_efimovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m27/father", "petr_efimovich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f5/father", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-405/1839/death/f6/relative1", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f17/godfather", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m21/father", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/witness3", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/16/witness1", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f1/godfather", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m9/godfather", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/13/witness4", "petr_efimovich_chapaev"),
       mention("r1:Журавкино/12-1-1767/1850/household/43/member1", "petr_efimovich_chepaev"),
       name=Name(surname="Чапаев", aliases=["Чепаев"]))

person("agafja_petrovna_2",
       mention("r1:Журавкино/57-1-405/1839/birth/f5/child", "agafja_petrovna_chapaeva"),
       mention("r1:Журавкино/57-1-405/1839/death/f6/deceased", "agafja_petrovna"))

person("efim_efimovich_chapaev",
       mention("r1:Журавкино/57-1-405/1839/birth/f30/father", "efim_efimovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f17/father", "efim_efimovich_chapaev"))

person("agafja_kapitonovna_chapaeva",
       mention("r1:Журавкино/57-1-405/1839/birth/f30/mother", "agafja_kapitonovna_chapaeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/f17/mother", "agafja_kapitonovna_chapaeva"))

# ai: Родился 7.03.1842, умер 22.03.1842, «3 недели».
person("agapit_ivanovich_chapaev",
       mention("r1:Журавкино/57-1-409/1842/birth/m11/child", "agapit_ivanovich_chapaev"),
       mention("r1:Журавкино/57-1-409/1842/death/m4/deceased", "agapit_ivanovich_chapaev"))

person("anastasija_ivanovna_chapaeva",
       mention("r1:Журавкино/57-1-406/1840/birth/m21/godmother", "anastasija_ivanovna_chapaeva"),
       mention("r1:Журавкино/57-6-225/1841/birth/f32/godmother", "anastasija_ivanovna_chapaeva"))
