# ai: Журавкино: какие записи — об одном человеке.
from verso.ru.dsl.persons import Name, Reject, mention, person

person("miron_georgievich",
       mention("r1:Журавкино/57-6-96/1818/birth/m18/child", "miron_georgievich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member6", "miron_egorovich"),
       mention("r1:Журавкино/57-6-168/1836/marriage/10/groom", "miron_egorovich"),
       mention("r1:Журавкино/57-6-225/1841/marriage/6/groom", "miron_egorovich_kulkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member2", "miron_egorovich"),
       name=Name(aliases=["Егорович"]))

# ai: Егор Кульков; дети рождались у него с 1814 по 1840 год. Первая жена Наталья Ивановна, вторая
# ai: Прасковья Степановна.
person("georgij_ivanovich",
       mention("r1:Журавкино/627-298-30/1794/birth/m12/child", "georgij_ivanovich"),
       mention("r1:Журавкино/12-1-229/1795/household/21/member7", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-76/1811/marriage/3/groom", "georgij_ivanovich"),
       mention("r1:Журавкино/57-6-90/1816/birth/m19/father", "georgij_ivanovich"),
       mention("r1:Журавкино/57-6-96/1818/birth/m18/father", "georgij_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f7/father", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-400/1828/birth/m5/father", "egor_ivanovich"),
       mention("r1:Журавкино/57-6-148/1832/birth/f17/father", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member2", "egor_ivanovich"),
       mention("r1:Журавкино/57-1-404/1835/birth/m32/father", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-404/1835/death/m26/relative1", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/57-6-172/1837/birth/m17/father", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-405/1839/death/m3/relative1", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-406/1840/birth/f10/father", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/57-6-225/1841/marriage/6/relative1", "egor_ivanovich_kulkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member1", "egor_ivanovich"),
       name=Name(aliases=["Егор"]))

person("taras_tarasovich_kulkov",
       mention("r1:Журавкино/57-6-100/1820/birth/m5/child", "taras_tarasovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member14", "taras_tarasovich"),
       mention("r1:Журавкино/57-6-172/1837/death/m18/deceased", "taras_tarasovich_kulkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member6", "taras_tarasovich"))

person("matvej_egorovich_kulkov",
       mention("r1:Журавкино/57-1-404/1835/birth/m32/child", "matvej_egorovich_kulkov"),
       mention("r1:Журавкино/57-1-404/1835/death/m26/deceased", "matvej_egorovich_kulkov"))

# ai: Вторая жена Егора Ивановича Кулькова, мать его детей с 1832 (женская № 17) по 1840 (женская №
# ai: 10) год, умерла в 1842-м (женская № 10), 45 лет. В ревизии 1834 года (двор 75) писец по ошибке
# ai: назвал её именем первой жены, «Наталья».
person("praskovja_stepanovna_kulkova",
       mention("r1:Журавкино/57-6-100/1820/birth/f12/godmother", "praskovja_stepanovna"),
       mention("r1:Журавкино/57-6-102/1821/birth/f16/godmother", "praskovja_stepanovna"),
       mention("r1:Журавкино/57-6-148/1832/birth/f17/mother", "praskovja_stepanovna_kulkova"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member3", "natalja"),
       mention("r1:Журавкино/57-1-404/1835/birth/m32/mother", "praskovja_stepanovna_kulkova"),
       mention("r1:Журавкино/57-6-172/1837/birth/m17/mother", "praskovja_stepanovna_kulkova"),
       mention("r1:Журавкино/57-1-406/1840/birth/f10/mother", "praskovja_stepanovna_kulkova"),
       mention("r1:Журавкино/57-1-409/1842/death/f10/deceased", "praskovja_stepanovna_kulkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member18", "praskovja_stepanovna"),
       reject=[Reject(Name(given="Наталья"))])

person("taras_ivanovich_kulkov",
       mention("r1:Журавкино/57-1-396/1819/marriage/2/groom", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-100/1820/birth/m5/father", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-105/1822/birth/f11/father", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-131/1829/birth/m3/father", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-134/1830/birth/f5/godfather", "taras_ivanovich"),
       mention("r1:Журавкино/57-1-402/1831/birth/m25/father", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-153/1833/birth/f26/father", "taras_ivanovich"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member9", "taras_ivanovich"),
       mention("r1:Журавкино/57-6-168/1836/birth/f16/father", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/57-6-172/1837/death/f8/relative1", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/57-6-172/1837/death/f20/relative1", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-405/1839/birth/f3/father", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-406/1840/marriage/13/witness4", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/57-1-409/1842/death/f14/relative1", "taras_ivanovich_kulkov"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member5", "taras_ivanovich"))

person("anna_ilinichna_kulkova",
       mention("r1:Журавкино/57-1-396/1819/marriage/2/bride", "anna_ilinichna"),
       mention("r1:Журавкино/57-6-105/1822/marriage/1/witness4", "anna_ilinichna"),
       mention("r1:Журавкино/57-1-400/1828/marriage/6/witness4", "anna_ilinichna"),
       mention("r1:Журавкино/57-6-131/1829/birth/f48/godmother", "anna_ilinichna"),
       mention("r1:Журавкино/57-6-153/1833/birth/f26/mother", "anna_ilinichna"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member10", "anna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f16/mother", "anna_ilinichna_kulkova"),
       mention("r1:Журавкино/57-1-405/1839/birth/f3/mother", "anna_ilinichna_kulkova"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member14", "anna_ilinichna"))

person("marfa_tarasovna_kulkova",
       mention("r1:Журавкино/57-6-168/1836/birth/f16/child", "marfa_tarasovna_kulkova"),
       mention("r1:Журавкино/57-6-172/1837/death/f8/deceased", "marfa_tarasovna_kulkova"))

person("makrina_tarasovna",
       mention("r1:Журавкино/57-6-105/1822/birth/f11/child", "makrina_tarasovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member11", "makrina_tarasovna"),
       mention("r1:Журавкино/57-6-168/1836/birth/f16/godmother", "makrina_tarasovna"),
       mention("r1:Журавкино/57-6-181/1838/birth/f31/godmother", "makrina_tarasovna"),
       mention("r1:Журавкино/57-6-225/1841/birth/m15/godmother", "makrina_tarasovna_kulkova"),
       mention("r1:Журавкино/57-1-409/1842/death/f14/deceased", "makrina_tarasovna"))

person("matrona_tarasovna",
       mention("r1:Журавкино/57-6-153/1833/birth/f26/child", "matrona_tarasovna"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member13", "matrona_tarasovna"),
       mention("r1:Журавкино/57-6-172/1837/death/f20/deceased", "matrona_tarasovna"))

person("vassa_egorovna",
       mention("r1:Журавкино/57-6-148/1832/birth/f17/child", "vassa_egorovna_kulkova"),
       mention("r1:Журавкино/12-1-1385/1834/household/75/member5", "vassa_egorovna"),
       mention("r1:Журавкино/12-1-1767/1850/household/85/member10", "vasilisa_egorovna"),
       name=Name(aliases=["Васса"]))

person("feoktist_egorovich_kulkov",
       mention("r1:Журавкино/57-6-172/1837/birth/m17/child", "feoktist_egorovich_kulkov"),
       mention("r1:Журавкино/57-1-405/1839/death/m3/deceased", "feoktist_egorovich_kulkov"))

# ai: Жена Егора Антоновича Кулькова: в списке избирателей 1917 года они записаны рядом (№ 404 и
# ai: 405).
person("agrippina_kirillovna_kulkova",
       mention("r1:Журавкино/57-7-81/1907/birth/m135/mother", "agrippina_kirillovna_kulkova"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/405/person", "agrippina_kirillovna_kulkova"))

person("egor_antonovich_kulkov",
       mention("r1:Журавкино/57-7-81/1907/birth/m135/father", "egor_antonovich_kulkov"),
       mention("r1:Журавкино/1068-1-1208/1917/listed/404/person", "egor_antonovich_kulkov"))
