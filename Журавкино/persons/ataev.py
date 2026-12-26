# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("ivan_vasilevich_ataev",
       mention("r1:Журавкино/12-1-229/1795/household/48/member33", "ivan_vasilevich"),
       mention("r1:Журавкино/57-1-391/1810/birth/m8/father", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-76/1811/birth/m16/father", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m22/father", "ivan_vasilevich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m16/father", "ivan_vasilevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member1", "ivan_vasilevich"),
       mention("r1:Журавкино/57-1-405/1839/marriage/3/relative1", "ivan_vasilevich_nokin"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member1", "ivan_vasilevich_ataev"),
       name=Name(surname="Атаев", aliases=["Нокин"]))

person("vasilij_kuzmich_ataev",
       mention("r1:Журавкино/57-6-153/1833/birth/m18/child", "vasilij_kuzmich_nokin"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member10", "vasilij_kuzmich"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member5", "vasilij_kuzmich_ataev"),
       name=Name(surname="Атаев", aliases=["Нокин"]))

person("lukjan_feofilaktovich_ataev",
       mention("r1:Журавкино/57-6-65/1808/birth/m12/child", "luka_feofilaktovich"),
       mention("r1:Журавкино/57-6-124/1827/marriage/16/groom", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-124/1827/birth/f53/father", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m7/godfather", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/f45/father", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-1-402/1831/death/f14/relative1", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m40/godfather", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/9/witness2", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m8/father", "lukjan_feofilaktovich_ataev"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member4", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/m5/father", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f7/godfather", "lukjan_feofilaktovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f12/father", "lukjan_feofilaktovich_ataev"),
       mention("r1:Журавкино/57-1-405/1839/death/f11/relative1", "lukjan_feofilaktovich_ataev"),
       mention("r1:Журавкино/57-1-406/1840/birth/f21/father", "lukjan_feofilaktovich_ataev"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member1", "lukjan_feofilaktovich"),
       name=Name(given="Лукьян", aliases=["Лука"]),
       reject=[Reject(Birth(Date(1808, 10, 10)))])

person("sergej_ivanovich_ataev",
       mention("r1:Журавкино/57-6-124/1827/marriage/6/groom", "sergej_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f20/father", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member4", "sergej_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f15/father", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f23/father", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-225/1841/birth/m23/father", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/death/f8/relative1", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/death/m21/relative1", "sergej_ivanovich_nokin"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member2", "sergej_ivanovich_ataev"),
       name=Name(surname="Атаев", aliases=["Нокин"]))

person("agapit_lukjanovich_ataev",
       mention("r1:Журавкино/57-6-153/1833/birth/m8/child", "agapit_lukjanovich_ataev"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member6", "agapit_lukjanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member2", "agapit_lukjanovich"))

person("agafja_gavriilovna_ataeva",
       mention("r1:Журавкино/57-6-124/1827/marriage/16/bride", "agafja_gavriilovna"),
       mention("r1:Журавкино/57-6-153/1833/birth/m8/mother", "agafja_gavriilovna_ataeva"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member5", "agafja"),
       mention("r1:Журавкино/57-6-168/1836/birth/m5/mother", "agafja_grigorevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f12/mother", "agafja_ivanovna_ataeva"),
       mention("r1:Журавкино/57-1-406/1840/birth/f21/mother", "agafja_grigorevna_ataeva"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member8", "agafja_gavriilovna"),
       name=Name(aliases=["Григорьевна"]),
       reject=[Reject(Name(patronymic="Григорьевна")), Reject(Name(patronymic="Ивановна"))])

# ai: В 1838 году (женская № 29) писец назвал его «Абмашкин», в 1835 и 1840 (женская № 9) годах —
# ai: «Атаев»: это один человек.
person("demid_feofilaktovich_ataev",
       mention("r1:Журавкино/57-6-90/1816/birth/m15/child", "demid_feofilaktovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/15/member8", "dementij_feofilaktovich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/5/groom", "demid_feofilaktovich_ataev"),
       mention("r1:Журавкино/57-6-168/1836/birth/f18/father", "demid_feofilaktovich"),
       mention("r1:Журавкино/57-6-181/1838/birth/f29/father", "demid_feofilaktovich_abmashkin"),
       mention("r1:Журавкино/57-1-406/1840/death/f9/relative1", "demid_feofilaktovich_ataev"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member5", "dementij_feofilaktovich"),
       name=Name(surname="Атаев", aliases=["Абмашкин", "Дементий"]),
       reject=[Reject(Birth(Date(1816, 8, 30)))])

person("iosif_kuzmich_ataev",
       mention("r1:Журавкино/57-1-404/1835/birth/m18/child", "iosif_kuzmich_nokin"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member6", "iosif_kuzmich_ataev"),
       name=Name(surname="Атаев", aliases=["Нокин"]))

# ai: Дочь Сергея Ивановича. В записи о её рождении 1836 года (женская № 15) отец назван «Нокин», а
# ai: в ревизии 1850 года двор её деда (двор 16) записан под фамилией Атаев.
person("feodosija_sergeevna_ataeva",
       mention("r1:Журавкино/57-6-168/1836/birth/f15/child", "feodosija_sergeevna_nokina"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member3", "feodosija_sergeevna_ataeva"),
       name=Name(surname="Атаева"),
       reject=[Reject(Name(maiden="Атаева"))])

person("praskovja_andreevna_ataeva",
       mention("r1:Журавкино/57-6-76/1811/birth/f8/child", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-118/1826/birth/f9/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-134/1830/birth/f37/godmother", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-148/1832/marriage/9/bride", "praskovja_andreevna"),
       mention("r1:Журавкино/57-6-148/1832/birth/m19/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/57-6-153/1833/birth/m18/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member9", "praskovja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m18/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/57-6-172/1837/birth/m30/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/57-1-405/1839/birth/f12/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f20/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/57-1-409/1842/birth/f21/mother", "praskovja_andreevna_nokina"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member10", "praskovja_ivanovna_ataeva"),
       name=Name(surname="Атаева", aliases=["Нокина", "Ивановна"]))

person("kuzma_ivanovich_ataev",
       mention("r1:Журавкино/57-6-76/1811/birth/m16/child", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/9/groom", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-148/1832/birth/m19/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-153/1833/birth/m18/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/12-1-1385/1834/household/16/member5", "kuzma_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m18/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-172/1837/birth/m30/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-6-181/1838/death/m9/relative1", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-405/1839/birth/f12/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f20/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/57-1-409/1842/birth/f21/father", "kuzma_ivanovich_nokin"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member4", "kuzma_ivanovich_ataev"),
       name=Name(surname="Атаев", aliases=["Нокин"]))

person("olga_matveevna",
       mention("r1:Журавкино/57-6-131/1829/birth/f13/godmother", "olga_matveevna"),
       mention("r1:Журавкино/57-1-402/1831/birth/m15/godmother", "olga_matveevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/52/member4", "olga_matveevna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f11/godmother", "olga_matveevna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m1/godmother", "olga_matveevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member14", "olga_matveevna_ataeva"))

# ai: Жена Демида Феофилактовича; в 1838 году (женская № 29) писец назвал всю семью Абмашкиными.
person("praskovja_ivanovna_ataeva",
       mention("r1:Журавкино/57-1-404/1835/marriage/5/bride", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f18/mother", "praskovja_ivanovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f29/mother", "praskovja_ivanovna_abmashkina"),
       mention("r1:Журавкино/12-1-1767/1850/household/15/member10", "praskovja_ivanovna"),
       name=Name(surname="Атаева", aliases=["Абмашкина"]))

# ai: Родилась 25.08.1838 (женская № 29), умерла 17.09.1840 (женская № 9), «год». В записи о
# ai: рождении семья названа Абмашкиными.
person("natalja_demidovna_ataeva",
       mention("r1:Журавкино/57-6-181/1838/birth/f29/child", "natalja_demidovna_abmashkina"),
       mention("r1:Журавкино/57-1-406/1840/death/f9/deceased", "natalja_demidovna"),
       name=Name(maiden="Атаева", aliases=["Абмашкина"]))

person("erofej_ivanovich",
       mention("r1:Журавкино/12-1-1385/1834/household/16/member12", "erofej_ivanovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/16/member7", "erofej_ivanovich_ataev"))

person("darja_lukjanovna",
       mention("r1:Журавкино/57-6-181/1838/birth/f12/child", "darja_lukjanovna_ataeva"),
       mention("r1:Журавкино/57-1-405/1839/death/f11/deceased", "darja_lukjanovna"))
