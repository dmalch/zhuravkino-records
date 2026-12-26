# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Burial, CauseOfDeath, Date, Death, Known, Name, Reject, mention, person

person("demid_jakovlevich_suraev",
       mention("r1:Журавкино/57-1-406/1840/birth/m16/child", "demid_jakovlevich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member7", "dementij_feofanovich"),
       name=Name(aliases=["Феофанович"]))

person("stepanida_jakovlevna_suraeva",
       mention("r1:Журавкино/57-6-148/1832/birth/m12/mother", "stepanida_jakovlevna_suraeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member11", "stepanida"),
       mention("r1:Журавкино/57-1-404/1835/birth/f22/mother", "stepanida_jakovlevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/m9/godmother", "stepanida_jakovlevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/58/member4", "stepanida_jakovlevna"),
       name=Name(aliases=["Стефанида"]))

person("mihail_gordeevich_suraev",
       mention("r1:Журавкино/57-6-65/1808/birth/m14/child", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-124/1827/birth/m12/father", "mihail_gordeevich"),
       mention("r1:Журавкино/57-1-400/1828/death/m6/relative1", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f38/father", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-134/1830/death/f13/relative1", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f5/godfather", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m12/father", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member10", "mihail_gordeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m4/godfather", "mihail_gordeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/f22/father", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/7/witness2", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m26/godfather", "mihail_gordeevich"),
       mention("r1:Журавкино/57-6-181/1838/birth/m14/godfather", "mihail_gordeevich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/4/witness2", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/7/witness2", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/57-6-225/1841/birth/f24/godfather", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-409/1842/marriage/1/witness2", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m10/godfather", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-409/1842/birth/f33/godfather", "mihail_gordeevich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/58/member1", "mihail_gordeevich"),
       reject=[Reject(Birth(Date(1808, 9, 13)))])

person("fedor_mihajlovich_suraev",
       mention("r1:Журавкино/57-6-148/1832/birth/m12/child", "fedor_mihajlovich_suraev"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member12", "fedor_mihajlovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/58/member2", "fedor_mihajlovich"))

person("pimen_gordeevich_suraev",
       mention("r1:Журавкино/57-1-394/1815/marriage/3/groom", "pimen_gordeevich"),
       mention("r1:Журавкино/57-1-396/1819/birth/m8/father", "pimen_gordeevich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/5/witness2", "pimen_gordeevich"),
       mention("r1:Журавкино/57-1-400/1828/marriage/5/witness2", "pimen_gordeevich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m42/father", "pimen_korneevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m4/father", "pimen_gordeevich"),
       mention("r1:Журавкино/57-6-153/1833/death/m17/relative1", "pimen_gordeevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m32/godfather", "pimen_gordeevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member4", "pimen_gordeevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m2/father", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-404/1835/birth/m28/godfather", "pimen_gordeevich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/8/witness2", "pimen_gordeevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m15/father", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f10/godfather", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-405/1839/marriage/5/witness1", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m3/father", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/death/m6/relative1", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f9/godfather", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/witness1", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/57-1-409/1842/birth/m7/father", "pimen_gordeevich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member2", "pimen_gordeevich"),
       name=Name(aliases=["Пимон"]),
       reject=[Reject(Name(patronymic="Корнеевич"))])

person("nikifor_pimenovich_suraev",
       mention("r1:Журавкино/57-1-404/1835/birth/m2/child", "nikifor_pimenovich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member13", "nikifor_pimenovich"),
       mention("r1:Журавкино/57-6-367/1853/birth/f41/godfather", "nikifor_pimenovich_suraev"))

person("anna_jakovlevna_suraeva",
       mention("r1:Журавкино/12-1-1385/1834/household/51/member5", "anna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m2/mother", "anna_jakovlevna_suraeva"),
       mention("r1:Журавкино/57-6-172/1837/birth/m15/mother", "anna_jakovlevna_suraeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m3/mother", "anna_efimovna_suraeva"),
       mention("r1:Журавкино/57-1-409/1842/birth/m7/mother", "anna_jakovlevna_suraeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member4", "anna_jakovlevna"),
       name=Name(aliases=["Ефимовна"]))

person("andrej_pimenovich_suraev",
       mention("r1:Журавкино/57-6-172/1837/birth/m15/child", "adrian_pimenovich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member14", "andrej_pimenovich"),
       name=Name(given="Андрей", aliases=["Адриан"]),
       known=[Known(Burial(Date(1858, 12, 16))), Known(CauseOfDeath("колики"))],
       fixed=[Death(Date(1858, 12, 15), place="Журавкино"), Burial(Date(1858, 12, 16), place="Журавкино")])

person("jakov_pimenovich_suraev",
       mention("r1:Журавкино/57-1-396/1819/birth/m8/child", "feodosij_pimenovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m35/godfather", "jakov_pimenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member6", "feofan_pimenovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/11/groom", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-6-181/1838/birth/m14/father", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-6-181/1838/death/m27/relative1", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-1-405/1839/birth/f7/godfather", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/birth/m16/father", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-6-225/1841/marriage/8/witness3", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/57-6-225/1841/birth/m36/godfather", "jakov_pimenovich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member3", "feofan_pimenovich"),
       mention("r1:Журавкино/57-6-397/1856/marriage/3/witness1", "jakov_pimenovich_suraev"),
       name=Name(given="Яков", aliases=["Феодосий", "Феофан"]))

person("evdokija_fokichna_suraeva",
       mention("r1:Журавкино/57-6-172/1837/marriage/11/bride", "evdokija_fokichna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m14/mother", "evdokija_fokichna_suraeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m16/mother", "evdokija_fokichna_suraeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member6", "evdokija_fokichna"),
       name=Name(aliases=["Евдокея"]))

person("natalja_justinovna_suraeva",
       mention("r1:Журавкино/12-1-229/1795/household/36/member10", "natalja_justinovna"),
       mention("r1:Журавкино/57-6-124/1827/marriage/5/witness4", "natalja_justinovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/51/member3", "natalja"),
       mention("r1:Журавкино/57-6-181/1838/death/f10/deceased", "natalja_justinovna_suraeva"))

person("ivan_jakovlevich_suraev",
       mention("r1:Журавкино/57-6-181/1838/birth/m14/child", "ivan_jakovlevich_suraev"),
       mention("r1:Журавкино/57-6-181/1838/death/m27/deceased", "ivan_jakovlevich_suraev"))

person("kuzma_mitrofanovich_suraev",
       mention("r1:Журавкино/57-7-81/1904/birth/m98/godfather", "kuzma_mitrofanovich_suraev"),
       mention("r1:Журавкино/57-7-81/1907/birth/m56/godfather", "kuzma_mitrofanovich_suraev"))

person("petr_mitrofanovich_suraev",
       mention("r1:Журавкино/57-8-87/1909/birth/f27/godfather", "petr_mitrofanovich_suraev"),
       mention("r1:Журавкино/57-4-1244/1915/birth/f20/godfather", "petr_mitrofanovich_suraev"))

person("georgij_pimenovich_suraev",
       mention("r1:Журавкино/57-1-406/1840/birth/m3/child", "georgij_pimenovich_suraev"),
       mention("r1:Журавкино/57-1-406/1840/death/m6/deceased", "georgij_pimenovich_suraev"))

# ai: Родился 8.02.1842 (мужская № 7); та же дата стоит в ревизии 1850 года (двор 57). В обеих
# ai: записях он «Анисим».
person("onisim_pimenovich_suraev",
       mention("r1:Журавкино/57-1-409/1842/birth/m7/child", "onisim_pimenovich_suraev"),
       mention("r1:Журавкино/12-1-1767/1850/household/57/member15", "onisim_pimenovich"))

person("sofja_pimenovna_suraeva",
       mention("r1:Журавкино/57-1-406/1840/birth/m3/godmother", "sofja_pimenovna_suraeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/m16/godmother", "sofja_pimenovna_suraeva"))

# ai: Отчество в записи 1903 года (мужская № 19) неразборчиво; в списке избирателей 1917 года (№
# ai: 676) — «Сергеев».
person("jakov_sergeevich_suraev",
       mention("r1:Журавкино/57-7-81/1903/birth/m19/father", "jakov_suraev"),
       mention("r1:Журавкино/57-8-87/1909/birth/f28/godfather", "jakov_sergeevich_suraev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/676/person", "jakov_sergeevich_suraev"),
       name=Name(patronymic="Сергеевич"))

person("stepanida_aleksandrovna_suraeva",
       mention("r1:Журавкино/57-7-81/1903/birth/m19/mother", "stepanida_aleksandrovna_suraeva"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/677/person", "stepanida_aleksandrovna_suraeva"))

person("konstantin_mitrofanovich_suraev",
       mention("r1:Журавкино/57-7-81/1906/marriage/38/groom", "konstantin_mitrofanovich_suraev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/759/person", "konstantin_mitrofanovich_suraev"))

person("petr_vasilevich_suraev",
       mention("r1:Журавкино/57-4-1244/1915/marriage/24/groom", "petr_vasilevich_suraev"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/782/person", "petr_vasilevich_suraev"))
