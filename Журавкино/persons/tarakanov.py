# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Birth, Date, Name, Reject, mention, person

person("vasilij_kondratevich_tarakanov",
       mention("r1:Журавкино/57-6-90/1816/birth/m5/child", "vasilij_kondratevich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m53/godfather", "vasilij_kondratevich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m28/godfather", "vasilij_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member4", "vasilij_kondratevich"),
       mention("r1:Журавкино/57-1-404/1835/marriage/2/groom", "vasilij_kondratevich_trakanov"),
       mention("r1:Журавкино/57-1-404/1835/birth/f9/godfather", "vasilij_kondratevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m21/father", "vasilij_kondratevich_trakanov"),
       mention("r1:Журавкино/57-6-168/1836/death/m5/deceased", "vasilij_kondratevich_trakanov"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member2", "vasilij_kondratevich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]))

person("natalja_ivanovna_tarakanova",
       mention("r1:Журавкино/57-1-404/1835/marriage/2/bride", "natalja_ivanovna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m21/mother", "natalja_ivanovna_trakanova"),
       mention("r1:Журавкино/57-6-172/1837/birth/f13/mother", "natalja_ivanovna_trakanova"),
       mention("r1:Журавкино/57-6-181/1838/death/f11/relative1", "natalja_ivanovna_tarakanova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f40/mother", "natalja_ivanovna_tarakanova"),
       name=Name(surname="Тараканова", aliases=["Траканова"]))

person("nikita_vasilevich_tarakanov",
       mention("r1:Журавкино/57-1-404/1835/birth/m21/child", "nikita_vasilevich_trakanov"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member3", "nikita_vasilevich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]))

person("timofej_kondratevich_tarakanov",
       mention("r1:Журавкино/57-1-400/1828/birth/m20/child", "timofej_kondratevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member5", "timofej_kondratevich"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member4", "timofej_kondratevich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]),
       reject=[Reject(Birth(Date(1828, 4, 5)))])

person("praskovja_kondratevna_tarakanova",
       mention("r1:Журавкино/57-6-134/1830/birth/f37/child", "praskovja_kondratevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member9", "praskovja_kondratevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member8", "praskovja_kondratevna_tarakanova"),
       name=Name(surname="Тараканова", aliases=["Траканова"]))

person("kondratij_semenovich_tarakanov",
       mention("r1:Журавкино/12-1-229/1795/household/4/member13", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-65/1808/marriage/8/groom", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-68/1809/death/m17/relative1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f7/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-80/1813/death/f4/relative1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-80/1813/birth/m17/godfather", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-393/1814/birth/m4/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/death/m3/relative1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/marriage/2/witness2", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/1/witness2", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m5/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-90/1816/marriage/11/witness2", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-395/1817/birth/m7/godfather", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/f8/father", "kondratij_simonovich"),
       mention("r1:Журавкино/57-6-102/1821/death/f1/relative1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-397/1823/birth/f7/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f9/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m5/godfather", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m20/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-131/1829/marriage/2/witness2", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f37/father", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-148/1832/marriage/13/witness1", "kondratij_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member2", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/10/witness1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-6-172/1837/marriage/10/witness1", "kondratij_semenovich"),
       mention("r1:Журавкино/57-1-406/1840/marriage/4/witness1", "kondratij_semenovich_tarakanov"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member1", "kondratij_semenovich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]),
       reject=[Reject(Name(patronymic="Симонович"))])

person("evdokija_grigorevna_tarakanova",
       mention("r1:Журавкино/57-6-65/1808/marriage/8/bride", "evdokija_grigorevna"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member3", "evdokija"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member7", "evdokija_grigorevna_tarakanova"),
       name=Name(surname="Тараканова", aliases=["Траканова"]))

person("andrej_semenovich_tarakanov",
       mention("r1:Журавкино/12-1-229/1795/household/4/member14", "andrej_semenovich"),
       mention("r1:Журавкино/57-6-76/1811/birth/f8/father", "andrej_semenovich"),
       mention("r1:Журавкино/57-1-394/1815/birth/m4/father", "andrej_semenovich"),
       mention("r1:Журавкино/57-6-118/1826/birth/f8/father", "andrej_semenovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member10", "andrej_semenovich"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member11", "andrej_semenovich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]))

person("pavel_andreevich_tarakanov",
       mention("r1:Журавкино/57-1-394/1815/birth/m4/child", "pavel_andreevich"),
       mention("r1:Журавкино/57-6-148/1832/birth/m19/godfather", "pavel_andreevich"),
       mention("r1:Журавкино/57-6-153/1833/birth/m18/godfather", "pavel_andreevich"),
       mention("r1:Журавкино/12-1-1385/1834/household/40/member12", "pavel_andreevich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m18/godfather", "pavel_andreevich"),
       mention("r1:Журавкино/57-6-172/1837/birth/m30/godfather", "pavel_andreevich"),
       mention("r1:Журавкино/57-1-405/1839/birth/f12/godfather", "pavel_andreevich_tarakanov"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member6", "pavel_andreevich_tarakanov"),
       name=Name(surname="Тараканов", aliases=["Траканов"]),
       reject=[Reject(Birth(Date(1815, 1, 12)))])

person("vasilisa_alekseevna",
       mention("r1:Журавкино/57-6-172/1837/birth/m32/godmother", "vasilisa_alekseevna"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member9", "vasilisa_alekseevna_tarakanova"))

# ai: Крестила у Натальи Ивановны Тракановой: 1835 (мужская № 21), 1837 (женская № 13) и 1839
# ai: (женская № 40) годы. В последней записи она «Траканова»; её отца ревизия 1850 года (двор 45)
# ai: пишет «Таракановым».
person("feodosija_kondratevna_2",
       mention("r1:Журавкино/12-1-1385/1834/household/40/member6", "feodosija_kondratevna"),
       mention("r1:Журавкино/57-1-404/1835/birth/m21/godmother", "feodosija_kondratevna"),
       mention("r1:Журавкино/57-6-172/1837/birth/f13/godmother", "feodosija_kondratevna"),
       mention("r1:Журавкино/57-1-405/1839/birth/f40/godmother", "feodosija_kondratevna_tarakanova"))

person("pelageja_naumovna",
       mention("r1:Журавкино/57-1-404/1835/birth/f9/godmother", "pelageja_naumovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/m11/godmother", "pelageja_naumovna"),
       mention("r1:Журавкино/57-1-409/1842/birth/m11/godmother", "pelageja_naumovna_trakanova"),
       mention("r1:Журавкино/12-1-1767/1850/household/45/member10", "pelageja_naumovna_tarakanova"),
       name=Name(surname="Тараканова", aliases=["Траканова"]))
